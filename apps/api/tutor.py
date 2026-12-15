"""Pilot quota. The unique slot is the concurrency gate across API workers."""

import asyncio
import hashlib
import json
import time
from typing import Literal
from uuid import UUID

from fastapi import HTTPException
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import insert, select, update
from sqlalchemy.exc import IntegrityError

from . import providers
from .db import engine
from .schema_v1 import attempts
from .schema_v2 import turns

CREDITS = 5
MAX_DISPATCHES = 8


class Question(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    request_id: UUID
    provider: Literal["demo", "openmaic", "deepseek"]
    revision: int
    step: int = Field(strict=True, ge=0, le=2)
    x: int = Field(strict=True)
    y: int = Field(strict=True)
    question: str = Field(min_length=1, max_length=600)
    lab_result: Literal["passed", "mismatch", "error", "timeout"] | None = None


def balance(db, uid, mode):
    statuses = db.scalars(
        select(turns.c.status).filter_by(learner=uid, provider=mode)
    ).all()
    return dict(
        provider=mode,
        remaining=CREDITS - sum(s != "released" for s in statuses),
        available=len(statuses) < MAX_DISPATCHES,
        dispatches=len(statuses),
    )


def status(uid):
    mode = providers.provider_for(uid)
    if mode == "off":
        return dict(provider=mode)
    with engine.connect() as db:
        return balance(db, uid, mode)


def ask(uid, item, q):
    mode = providers.provider_for(uid)
    if mode != q.provider:
        raise HTTPException(403, "Tutor access changed. Reopen the lesson.")
    controls = {}
    for c, v in zip(item.activity.controls, [q.x, q.y]):
        if not c.min <= v <= c.max:
            raise HTTPException(422, "Outside the supported range.")
        controls[c.label] = v
    rid = str(q.request_id)
    key = dict(learner=uid, request_id=rid)
    scope = dict(learner=uid, lesson=item.id, revision=item.revision)
    fingerprint = hashlib.sha256((item.id + q.model_dump_json()).encode()).hexdigest()
    try:
        with engine.begin() as db:
            old = db.execute(select(turns).filter_by(**key)).first()
            wallet = balance(db, uid, mode)
            if old:
                if old.fingerprint != fingerprint or old.status != "settled":
                    raise HTTPException(409, "Request already reserved or closed.")
                return dict(**wallet, reply=old.reply, request_id=rid)
            if not wallet["remaining"] or not wallet["available"]:
                raise HTTPException(
                    402, "Pilot limit reached. Prepared hints remain available."
                )
            last = db.scalar(
                select(attempts.c.payload)
                .filter_by(**scope)
                .order_by(attempts.c.created.desc())
                .limit(1)
            )
            db.execute(
                insert(turns).values(
                    **scope,
                    request_id=rid,
                    provider=mode,
                    slot=wallet["dispatches"] + 1,
                    created=time.time_ns(),
                    fingerprint=fingerprint,
                    status="held",
                )
            )
    except IntegrityError:
        raise HTTPException(
            409, "Concurrent request. Reopen the lesson to check your balance."
        )
    context = dict(
        lesson=item.public(),
        step=["learn", "experiment", "check"][q.step],
        controls=controls,
        lab_result=q.lab_result if item.activity.kind in ("python", "sql") else None,
        last=json.loads(last) if last else None,
    )
    try:
        reply, tokens = asyncio.run(providers.teach(mode, context, q.question, rid))
        if (
            not isinstance(reply, str)
            or not 0 < len(reply.strip()) <= 4000
            or "\x00" in reply
        ):
            raise ValueError("Invalid reply")
        reply = reply.strip()
        reply.encode()
    except Exception:
        # Provider errors may contain secrets or learner input.
        reply, tokens = None, None
    with engine.begin() as db:
        db.execute(
            update(turns)
            .filter_by(**key, status="held")
            .values(
                status="settled" if reply else "released", reply=reply, tokens=tokens
            )
        )
        wallet = balance(db, uid, mode)
    if not reply:
        raise HTTPException(
            503,
            "Tutor unavailable. Test credit released. Try the prepared hint in Check.",
        )
    return dict(**wallet, reply=reply, request_id=rid)
