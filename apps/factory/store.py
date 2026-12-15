"""Append-only editorial snapshots. A single writer serializes decisions."""

import json
import sqlite3
from contextlib import contextmanager
from fastapi import HTTPException
from apps.api.content import ROOT, Strict, Lesson
from apps.api.courses import Course
from apps.api.releases import Publication, Seal, digest, signature, seeds, encode
from apps.studio.planning import Pack, briefs


class Draft(Strict):
    course: Course
    lessons: list[Lesson]
    resources: Pack

    def publication(self):
        return Publication(course=self.course, lessons=self.lessons)

    def prepare(self, prior):
        self.course.revision = prior.course.revision + 1 if prior else 1
        previous = {l.id: l for l in prior.lessons} if prior else {}
        if len(self.lessons) != len(self.course.entries()):
            raise ValueError("Missing lessons")
        for l, e in zip(self.lessons, self.course.entries()):
            l.course = self.course.title
            old = previous.get(l.id)
            l.revision = 1
            if old:
                l.revision = old.revision + int(
                    l.model_dump(exclude={"revision"})
                    != old.model_dump(exclude={"revision"})
                )
            e.revision = l.revision
        pub = self.publication()
        pub.successor(prior)
        briefs(self.course, self.resources, {l.id: l for l in self.lessons})
        if len(encode(self.model_dump())) > 1800000:
            raise ValueError("Course exceeds pilot size limit")


@contextmanager
def session(home):
    db = sqlite3.connect(home / "studio.db")
    db.row_factory = sqlite3.Row
    try:
        with db:
            db.execute("BEGIN IMMEDIATE")
            yield db
    finally:
        db.close()


def append(db, draft, state, role, note, package=None):
    data = draft.model_dump()
    db.execute(
        """INSERT INTO history(course,state,role,note,content,hash,package)
                VALUES(?,?,?,?,?,?,?)""",
        (draft.course.id, state, role, note, json.dumps(data), digest(data), package),
    )


def setup(home):
    with session(home) as db:
        db.execute("""CREATE TABLE IF NOT EXISTS history (
        id INTEGER PRIMARY KEY, course TEXT, state TEXT, role TEXT, note TEXT,
        content TEXT, hash TEXT, package BLOB, created TEXT DEFAULT CURRENT_TIMESTAMP)""")
        for cid, p in seeds().items():
            if not latest(db, cid):
                pack = Pack.model_validate_json(
                    (ROOT / "resources" / (cid + ".json")).read_bytes()
                )
                append(
                    db,
                    Draft(course=p.course, lessons=p.lessons, resources=pack),
                    "published",
                    "system",
                    "Bundled pilot",
                )


def latest(db, cid, published=False):
    return db.execute(
        "SELECT * FROM history WHERE course=? AND (?=0 OR state='published') ORDER BY id DESC LIMIT 1",
        (cid, published),
    ).fetchone()


def summary(db):
    return [
        dict(row)
        for row in db.execute("""SELECT id,course,state,created,hash,
    json_extract(content,'$.course.title') AS title,json_extract(content,'$.course.revision') AS revision
    FROM history WHERE id IN (SELECT max(id) FROM history GROUP BY course) ORDER BY course""")
    ]


def snapshot(db, cid):
    row = latest(db, cid)
    if not row:
        raise HTTPException(404, "Unknown course")
    history = [
        dict(r)
        for r in db.execute(
            "SELECT id,state,role,note,created,hash,package IS NOT NULL AS downloadable FROM history WHERE course=? ORDER BY id DESC",
            (cid,),
        )
    ]
    return dict(draft=json.loads(row["content"]), history=history)


def check(db, cid, version):
    row = latest(db, cid)
    if version != (row["id"] if row else 0):
        raise HTTPException(409, "This draft has changed. Reopen the course.")
    return row


def save(db, draft, version):
    cid = draft.course.id
    row = check(db, cid, version)
    if row and row["state"] in ("review", "approved"):
        raise HTTPException(409, "Return the draft for changes before editing.")
    prior = latest(db, cid, True)
    draft.prepare(
        Draft.model_validate_json(prior["content"]).publication() if prior else None
    )
    if row and row["hash"] == digest(draft.model_dump()):
        raise HTTPException(409, "No changes to save.")
    for other in summary(db):
        if other["course"] != cid:
            old = Draft.model_validate_json(latest(db, other["course"])["content"])
            if {l.id for l in old.lessons} & {l.id for l in draft.lessons}:
                raise ValueError("Lesson ID already in use")
    append(db, draft, "draft", "author", "Saved revision")


def decide(db, cid, version, action, role, note, key):
    row = check(db, cid, version)
    transitions = {
        ("author", "draft", "submit"): "review",
        ("reviewer", "review", "return"): "changes",
        ("reviewer", "review", "approve"): "approved",
        ("publisher", "approved", "return"): "changes",
        ("publisher", "approved", "publish"): "published",
    }
    state = transitions.get((role, row["state"], action)) if row else None
    if not state:
        raise HTTPException(403, "This role or state cannot make that decision.")
    draft = Draft.model_validate_json(row["content"])
    if digest(draft.model_dump()) != row["hash"]:
        raise ValueError("Saved draft integrity check failed")
    package = None
    if state == "published":
        prior = latest(db, cid, True)
        base = (
            Draft.model_validate_json(prior["content"]).publication() if prior else None
        )
        draft.prepare(base)
        if digest(draft.model_dump()) != row["hash"]:
            raise ValueError("Approval is stale")
        seal = Seal(
            schemaVersion=1,
            approved=True,
            review_digest=row["hash"],
            parent=digest(base.model_dump()) if base else "",
            publication=draft.publication(),
        )
        package = encode(dict(seal=seal.model_dump(), signature=signature(seal, key)))
    append(db, draft, state, role, note, package)
