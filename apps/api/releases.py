"""Verify optional private pilot releases before exposing any course."""

import hashlib
import hmac
import json
import os
from pathlib import Path
from typing import Literal
from pydantic import Field, model_validator
from .content import Lesson, Strict, catalogue
from .courses import Course, curriculum


def encode(data):
    return json.dumps(
        data, sort_keys=True, separators=(",", ":"), allow_nan=False
    ).encode()


def digest(data):
    return hashlib.sha256(encode(data)).hexdigest()


class Publication(Strict):
    course: Course
    lessons: list[Lesson]

    @model_validator(mode="after")
    def validate_outline(self):
        entries = self.course.entries()
        if not entries[0].preview or any(e.preview for e in entries[1:]):
            raise ValueError("Only the first lesson can be a preview")
        if len(set(l.id for l in self.lessons)) != len(entries) or len(
            self.lessons
        ) != len(entries):
            raise ValueError("Duplicate or missing lesson")
        for e, l in zip(entries, self.lessons):
            if (e.id, e.revision, self.course.title) != (l.id, l.revision, l.course):
                raise ValueError("Lesson order, course or revision mismatch")
        return self

    def successor(self, prior):
        if self.course.revision != (prior.course.revision + 1 if prior else 1):
            raise ValueError("Course revision gap")
        old = {l.id: l for l in prior.lessons} if prior else {}
        for lesson in self.lessons:
            before = old.pop(lesson.id, None)
            expected = 1
            if before:
                changed = lesson.model_dump(exclude={"revision"}) != before.model_dump(
                    exclude={"revision"}
                )
                expected = before.revision + int(changed)
            if lesson.revision != expected:
                raise ValueError("Invalid lesson revision")
        if old:
            raise ValueError("Removing released lessons requires a migration")


class Seal(Strict):
    schemaVersion: Literal[1]
    approved: Literal[True]
    review_digest: str = Field(pattern="^[a-f0-9]{64}$")
    parent: str
    publication: Publication


def signature(seal, key):
    if len(key) < 32:
        raise ValueError("Release key too short")
    return hmac.new(key.encode(), encode(seal.model_dump()), "sha256").hexdigest()


def seeds():
    lessons = catalogue()
    courses, _ = curriculum(lessons)
    return {
        c.id: Publication(course=c, lessons=[lessons[e.id] for e in c.entries()])
        for c in courses.values()
    }


def load_releases(folder, key):
    result = seeds()
    if not folder.is_dir() or len(key) < 32:
        raise ValueError("Missing release directory or key")
    pending = []
    for path in folder.glob("*.json"):
        if path.stat().st_size > 4000000:
            raise ValueError("Oversize release")
        data = json.loads(path.read_bytes())
        seal = Seal.model_validate(data["seal"])
        if not hmac.compare_digest(signature(seal, key), data["signature"]):
            raise ValueError("Invalid release signature")
        pending.append(seal)
    for seal in sorted(pending, key=lambda s: s.publication.course.revision):
        pub = seal.publication
        cid = pub.course.id
        prior = result.get(cid)
        if seal.parent != (digest(prior.model_dump()) if prior else ""):
            raise ValueError("Release parent mismatch")
        pub.successor(prior)
        result[cid] = pub
    ids = [l.id for p in result.values() for l in p.lessons]
    if len(ids) != len(set(ids)):
        raise ValueError("Lesson ID collision")
    return result


def live():
    folder = os.getenv("ACADEMY_RELEASE_DIR")
    pubs = (
        load_releases(Path(folder), os.environ["ACADEMY_RELEASE_KEY"])
        if folder
        else seeds()
    )
    return (
        {l.id: l for p in pubs.values() for l in p.lessons},
        {cid: p.course for cid, p in pubs.items()},
        {
            e.id: None if e.preview else cid
            for cid, p in pubs.items()
            for e in p.course.entries()
        },
    )
