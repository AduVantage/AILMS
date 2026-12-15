"""Run from repository root with python -m apps.studio."""

import argparse
import json
from apps.api.courses import curriculum
from apps.api.content import ROOT
from .planning import Pack, briefs
from pathlib import Path
from apps.api.content import Lesson, catalogue

parser = argparse.ArgumentParser(
    description="Check a curated draft or list the published catalogue"
)
parser.add_argument("draft", nargs="?", type=Path)
parser.add_argument("--plan", help="Print a course's source-grounded lesson briefs")
parser.add_argument("--resources", type=Path, default=ROOT / "resources")
args = parser.parse_args()
published = catalogue()
courses, _ = curriculum(published)
if args.plan:
    if args.plan not in courses:
        parser.error("Unknown course")
    course = courses[args.plan]
    pack = Pack.model_validate_json(
        (args.resources / (course.id + ".json")).read_bytes()
    )
    print(json.dumps(briefs(course, pack, published), indent=2, ensure_ascii=False))
elif args.draft:
    draft = Lesson.model_validate_json(args.draft.read_bytes())
    prior = published.get(draft.id)
    if prior and draft.revision <= prior.revision and draft.digest() != prior.digest():
        parser.error("Edited content requires a new revision")
    print("Draft validated. Editorial approval still required.")
    print(draft.id, draft.revision, draft.digest())
    for source in draft.private.sources:
        print(source.rights, source.title)
else:
    for course in courses.values():
        pack = Pack.model_validate_json(
            (args.resources / (course.id + ".json")).read_bytes()
        )
        print(course.id, len(briefs(course, pack, published)), "lessons covered")
    for item in published.values():
        print(item.id, item.revision, item.digest())
