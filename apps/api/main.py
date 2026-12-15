import hashlib
import json
import os
import secrets
import time
from uuid import UUID

from fastapi import FastAPI, HTTPException, Request, Response, Depends
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, ConfigDict
from sqlalchemy import delete, select, update, insert
from sqlalchemy.exc import IntegrityError

from .releases import live
from .schema_v3 import enrolments
from .db import engine
from . import tutor
from . import review, commerce
from .schema_v2 import turns
from .schema_v4 import orders
from .schema_v1 import users, attempts, sessions, states

app = FastAPI(title="AduVantage Academy", version="0.1.0")
lessons, courses, restricted = live()
cookie = "adu_session"
ttl = 86400 * 7


@app.middleware("http")
async def guard(request: Request, call_next):
    if (
        request.method not in ("GET", "HEAD")
        and request.headers.get("x-academy") != "1"
    ):
        return JSONResponse({"detail": "Use the academy client."}, status_code=403)
    response = await call_next(request)
    response.headers["Cache-Control"] = "no-store"
    response.headers["X-Content-Type-Options"] = "nosniff"
    return response


def session_id(request):
    return hashlib.sha256(request.cookies.get(cookie, "").encode()).hexdigest()


def account(request: Request):
    with engine.connect() as db:
        row = db.execute(
            select(users.c.id, users.c.name)
            .join(sessions)
            .where(
                sessions.c.digest == session_id(request),
                sessions.c.expires > int(time.time()),
            )
        ).first()
    if not row:
        raise HTTPException(401, "Sign in to save your work.")
    return row


class Credentials(BaseModel):
    name: str = Field(pattern=r"^[a-zA-Z0-9_-]{3,32}$")
    password: str = Field(min_length=10, max_length=128)


def derive(password, salt):
    return hashlib.scrypt(
        password.encode(), salt=bytes.fromhex(salt), n=32768, r=8, p=1, maxmem=67108864
    ).hex()


@app.post("/api/auth/{action}")
def authenticate(action: str, body: Credentials, request: Request, response: Response):
    if action not in ("login", "register"):
        raise HTTPException(404)
    name = body.name.lower()
    token = secrets.token_hex(32)
    try:
        with engine.begin() as db:
            if action == "register":
                salt = secrets.token_hex(16)
                hashed = salt + "." + derive(body.password, salt)
                uid = db.execute(
                    insert(users).values(name=name, password=hashed)
                ).inserted_primary_key[0]
            else:
                row = db.execute(select(users).where(users.c.name == name)).first()
                salt, expected = row.password.split(".") if row else ("00" * 16, "")
                if not secrets.compare_digest(derive(body.password, salt), expected):
                    raise HTTPException(401, "Check your username and password.")
                uid = row.id
            db.execute(delete(sessions).where(sessions.c.digest == session_id(request)))
            db.execute(
                insert(sessions).values(
                    digest=hashlib.sha256(token.encode()).hexdigest(),
                    learner=uid,
                    expires=int(time.time()) + ttl,
                )
            )
    except IntegrityError:
        raise HTTPException(409, "Username unavailable.")
    response.set_cookie(
        cookie,
        token,
        httponly=True,
        secure=os.getenv("SECURE_COOKIES") == "1",
        max_age=ttl,
        samesite="lax",
        path="/api",
    )
    return {"name": name}


@app.post("/api/logout")
def logout(request: Request, response: Response):
    with engine.begin() as db:
        db.execute(delete(sessions).where(sessions.c.digest == session_id(request)))
    response.delete_cookie(cookie, path="/api")
    return {"ok": True}


@app.get("/api/health")
def health():
    with engine.connect() as db:
        db.execute(select(users.c.id).limit(1))
    return {"ok": True, "lessons": len(lessons)}


@app.get("/api/catalogue")
def browse():
    return [x.public() for x in lessons.values() if not restricted[x.id]]


@app.get("/api/courses")
def outlines():
    return [
        dict(course.outline(lessons), sandbox=commerce.sandbox(course.id))
        for course in courses.values()
    ]


def memberships(db, uid):
    rows = db.execute(select(enrolments).filter_by(learner=uid))
    return {
        r.course
        for r in rows
        if r.course in courses and courses[r.course].revision == r.revision
    }


def course_key(course, revision, user, require=False):
    if course not in courses:
        raise HTTPException(404, "Unknown course.")
    if courses[course].revision != revision:
        raise HTTPException(409, "Course changed. Reload to review the outline.")
    key = dict(learner=user.id, course=course, revision=revision)
    if require:
        with engine.connect() as db:
            if course not in memberships(db, user.id):
                raise HTTPException(403, "Enrol first.")
    return key


@app.get("/api/account")
def receipts(user=Depends(account)):
    with engine.connect() as db:
        charges = (
            db.execute(
                select(
                    turns.c.request_id,
                    turns.c.lesson,
                    turns.c.status,
                    turns.c.provider,
                    turns.c.tokens,
                    turns.c.reply,
                )
                .filter_by(learner=user.id)
                .order_by(turns.c.created.desc())
            )
            .mappings()
            .all()
        )
        purchases = (
            db.execute(
                select(orders)
                .filter_by(learner=user.id)
                .order_by(orders.c.created.desc())
            )
            .mappings()
            .all()
        )
    return dict(turns=[dict(r) for r in charges], orders=[dict(r) for r in purchases])


@app.put("/api/courses/{course}/checkout/{revision}")
def checkout(course: str, revision: int, user=Depends(account)):
    key = course_key(course, revision, user)
    with engine.connect() as db:
        if course in memberships(db, user.id):
            raise HTTPException(409, "Already enrolled.")
    return commerce.checkout(key)


@app.get("/api/mock/{course}/{revision}")
def progress(course: str, revision: int, user=Depends(account)):
    return review.read(course_key(course, revision, user, True))


@app.post("/api/mock/{course}/{revision}/start")
def begin(course: str, revision: int, user=Depends(account)):
    return review.read(course_key(course, revision, user, True), True)


@app.post("/api/mock/{course}/{revision}/submit")
def submit(course: str, revision: int, body: review.Submission, user=Depends(account)):
    key = course_key(course, revision, user, True)
    return review.submit(key, [lessons[e.id] for e in courses[course].entries()], body)


@app.post("/api/mock/{course}/{revision}/challenge")
def dispute(course: str, revision: int, body: dict, user=Depends(account)):
    return review.challenge(
        course_key(course, revision, user, True), body.get("message")
    )


@app.put("/api/courses/{course}/enrol/{revision}")
def enrol(course: str, revision: int, user=Depends(account)):
    key = course_key(course, revision, user)
    if commerce.sandbox(course):
        raise HTTPException(403, "Sandbox checkout required.")
    try:
        with engine.begin() as db:
            db.execute(insert(enrolments).values(**key, created=time.time_ns()))
    except IntegrityError:
        with engine.connect() as db:
            if course not in memberships(db, user.id):
                raise
    return home(user)


@app.get("/api/lessons/{lesson}")
def read_lesson(lesson: str, revision: int, request: Request):
    user = account(request) if restricted.get(lesson) else None
    return lesson_by_id(lesson, revision, user).public()


def lesson_by_id(lesson, revision, user):
    item = lessons.get(lesson)
    if not item:
        raise HTTPException(404)
    if restricted[lesson]:
        with engine.connect() as db:
            if restricted[lesson] not in memberships(db, user.id):
                raise HTTPException(403, "Enrol in this course first.")
    if item.revision != revision:
        raise HTTPException(409, "Lesson changed. Reload before continuing.")
    return item


@app.get("/api/me")
def home(user=Depends(account)):
    with engine.connect() as db:
        enrolled = memberships(db, user.id)

        def visible(r):
            return (
                r.lesson in lessons
                and r.revision == lessons[r.lesson].revision
                and (not restricted[r.lesson] or restricted[r.lesson] in enrolled)
            )

        saved = {
            r.lesson: {**json.loads(r.payload), "version": r.version}
            for r in db.execute(select(states).where(states.c.learner == user.id))
            if visible(r)
        }
        results = [
            dict(lesson=r.lesson, **json.loads(r.payload))
            for r in db.execute(
                select(attempts)
                .where(attempts.c.learner == user.id)
                .order_by(attempts.c.created.desc())
            )
            if visible(r)
        ]
    return {
        "name": user.name,
        "saved": saved,
        "results": results,
        "enrolled": sorted(enrolled),
    }


class Checkpoint(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    version: int = Field(ge=0)
    revision: int
    step: int = Field(ge=0, le=2)
    x: int
    y: int
    note: str = Field(max_length=3000)
    code: str = Field(default="", max_length=4000)
    bookmark: bool = False


@app.put("/api/checkpoints/{lesson}")
def save(lesson: str, body: Checkpoint, user=Depends(account)):
    item = lesson_by_id(lesson, body.revision, user)
    for c, v in zip(item.activity.controls, [body.x, body.y]):
        if not c.min <= v <= c.max:
            raise HTTPException(422, "Outside the supported range.")
    key = dict(learner=user.id, lesson=lesson, revision=item.revision)
    data = dict(
        payload=body.model_dump_json(exclude={"version"}), version=body.version + 1
    )
    conflict = HTTPException(
        409, "Another session saved changes. Copy your notes and reload."
    )
    try:
        with engine.begin() as db:
            if not body.version:
                db.execute(insert(states).values(**key, **data))
            elif (
                db.execute(
                    update(states).filter_by(**key, version=body.version).values(**data)
                ).rowcount
                != 1
            ):
                raise conflict
    except IntegrityError:
        raise conflict
    return {"version": data["version"]}


class Answer(BaseModel):
    request_id: UUID
    revision: int
    answer: float = Field(allow_inf_nan=False)
    assisted: bool = False


@app.post("/api/attempts/{lesson}")
def grade(lesson: str, body: Answer, user=Depends(account)):
    item = lesson_by_id(lesson, body.revision, user)
    key = dict(learner=user.id, request_id=str(body.request_id))
    result = dict(
        answer=body.answer,
        correct=abs(body.answer - item.private.answer) < 1e-6,
        assisted=body.assisted,
    )
    try:
        with engine.begin() as db:
            db.execute(
                insert(attempts).values(
                    **key,
                    lesson=lesson,
                    revision=item.revision,
                    payload=json.dumps(result),
                    created=time.time_ns(),
                )
            )
    except IntegrityError:
        with engine.connect() as db:
            row = db.execute(select(attempts).filter_by(**key)).one()
            if (
                row.lesson != lesson
                or row.revision != item.revision
                or json.loads(row.payload) != result
            ):
                raise HTTPException(409, "Attempt ID already used.")
    return result


@app.get("/api/tutor")
def tutor_status(user=Depends(account)):
    return tutor.status(user.id)


@app.post("/api/tutor/{lesson}")
def tutor_question(lesson: str, body: tutor.Question, user=Depends(account)):
    return tutor.ask(user.id, lesson_by_id(lesson, body.revision, user), body)
