import json, time
from uuid import uuid4
from fastapi import HTTPException
from pydantic import BaseModel, FiniteFloat
from sqlalchemy import select, insert, update
from sqlalchemy.exc import IntegrityError
from .schema_v4 import mocks
from .db import engine


class Submission(BaseModel):
    id: str
    answers: dict[str, FiniteFloat]


def read(scope, start=False):
    if start:
        try:
            with engine.begin() as db:
                db.execute(
                    insert(mocks).values(
                        **scope, id=str(uuid4()), deadline=int(time.time()) + 300
                    )
                )
        except IntegrityError:
            pass
    with engine.connect() as db:
        row = db.execute(select(mocks).filter_by(**scope)).first()
    if not row:
        if start:
            raise HTTPException(409, "Could not start practice.")
        return None
    return dict(
        id=row.id,
        remaining=max(0, row.deadline - int(time.time())),
        submitted=row.submitted,
        review=json.loads(row.review) if row.review else None,
        challenge=row.challenge,
        decision=row.decision,
    )


def submit(scope, items, body):
    if set(body.answers) != {l.id for l in items}:
        raise HTTPException(422, "Answer every question.")
    feedback = [
        dict(
            lesson=l.id,
            revision=l.revision,
            objective=l.goal,
            answer=body.answers[l.id],
            correct=abs(body.answers[l.id] - l.private.answer) < 1e-6,
            explanation=l.check.hint,
        )
        for l in items
    ]
    now = int(time.time())
    with engine.begin() as db:
        db.execute(
            update(mocks)
            .filter_by(**scope, id=body.id, submitted=None)
            .where(mocks.c.deadline > now)
            .values(review=json.dumps(feedback), submitted=now)
        )
    result = read(scope)
    if not result or result["id"] != body.id or not result["review"]:
        raise HTTPException(409, "Practice has expired or was never started.")
    return result


def challenge(scope, message):
    if not isinstance(message, str) or not 1 <= len(message.strip()) <= 600:
        raise HTTPException(422, "Provide a short reason.")
    with engine.begin() as db:
        changed = db.execute(
            update(mocks)
            .filter_by(**scope, challenge=None)
            .where(mocks.c.submitted.is_not(None))
            .values(challenge=message.strip())
        )
        if not changed.rowcount:
            raise HTTPException(409, "Submit the quiz first. One dispute per review.")
    return read(scope)
