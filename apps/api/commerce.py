"""Synthetic checkout only. Operator approval never accepts a browser-issued receipt."""

import os, time
from uuid import uuid4
from sqlalchemy import select, insert, update, delete
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
from .schema_v3 import enrolments
from .schema_v4 import orders
from .db import engine


def sandbox(course):
    return course in os.getenv("SANDBOX_COURSES", "").split(",")


def checkout(scope):
    if not sandbox(scope["course"]):
        raise HTTPException(409, "Free pilot course.")
    now = int(time.time())
    try:
        with engine.begin() as db:
            db.execute(
                insert(orders).values(
                    **scope,
                    id=str(uuid4()),
                    amount=100,
                    status="pending",
                    created=now,
                    updated=now,
                )
            )
    except IntegrityError:
        pass
    with engine.connect() as db:
        return dict(db.execute(select(orders).filter_by(**scope)).mappings().one())


def settle(oid, amount, event):
    with engine.begin() as db:
        row = db.execute(select(orders).filter_by(id=oid).with_for_update()).first()
        if not row or row.amount != amount:
            raise ValueError("Unknown order or incorrect test amount")
        if row.status == event:
            return
        if (row.status, event) not in [
            ("pending", "paid"),
            ("pending", "cancelled"),
            ("paid", "refunded"),
        ]:
            raise ValueError("Invalid or late event")
        scope = dict(learner=row.learner, course=row.course, revision=row.revision)
        change = db.execute(
            update(orders)
            .filter_by(id=oid, status=row.status)
            .values(status=event, updated=int(time.time()))
        )
        if not change.rowcount:
            raise ValueError("Concurrent event")
        if event == "paid":
            db.execute(insert(enrolments).values(**scope, created=time.time_ns()))
        elif event == "refunded":
            db.execute(delete(enrolments).filter_by(**scope))
