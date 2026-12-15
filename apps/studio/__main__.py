"""Run from repository root with python -m apps.studio."""

import argparse
from pathlib import Path
from apps.api.content import Lesson, catalogue

parser = argparse.ArgumentParser(
    description="Check a curated draft or list the published catalogue"
)
parser.add_argument("draft", nargs="?", type=Path)
args = parser.parse_args()
published = catalogue()
if args.draft:
    draft = Lesson.model_validate_json(args.draft.read_bytes())
    prior = published.get(draft.id)
    if prior and draft.revision <= prior.revision and draft.digest() != prior.digest():
        parser.error("Edited content requires a new revision")
    print("Draft validated. Editorial approval still required.")
    print(draft.id, draft.revision, draft.digest())
    for source in draft.private.sources:
        print(source.rights, source.title)
else:
    for item in published.values():
        print(item.id, item.revision, item.digest())
