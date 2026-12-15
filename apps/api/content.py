"""Publish only reviewed public fields. Never serve the source directory."""

from pathlib import Path
import hashlib
import json
from typing import Annotated, Literal
from pydantic import BaseModel, ConfigDict, Field, model_validator

ROOT = Path(__file__).resolve().parents[2]
Text = Annotated[str, Field(min_length=1, max_length=4000)]


class Strict(BaseModel):
    model_config = ConfigDict(
        extra="forbid", str_strip_whitespace=True, allow_inf_nan=False, strict=True
    )


class Control(Strict):
    label: Text
    min: int
    max: int
    initial: int

    @model_validator(mode="after")
    def limits(self):
        if not self.min <= self.initial <= self.max or self.min >= self.max:
            raise ValueError("Invalid control bounds")
        return self


class Lab(Strict):
    kind: Literal["motion", "gradient", "margins", "python", "sql"]
    controls: Annotated[list[Control], Field(min_length=2, max_length=2)]

    @model_validator(mode="after")
    def domain(self):
        x, y = self.controls
        if self.kind == "motion" and (
            x.min != 0 or x.max < 50 or y.min != 1 or y.max < 10
        ):
            raise ValueError("Force and mass controls must reach all reference cases")
        if self.kind == "margins" and (x.min <= 0 or y.min < 0):
            raise ValueError("Invalid price or cost")
        if self.kind == "gradient" and y.min <= max(abs(x.min), abs(x.max)):
            raise ValueError("Graph must contain the selected point")
        return self


class Check(Strict):
    question: Text
    unit: Text
    hint: Text


class Source(Strict):
    title: Text
    rights: Literal["original", "licensed", "public-domain"]


class Editorial(Strict):
    answer: float
    sources: Annotated[list[Source], Field(min_length=1)]


class Lesson(Strict):
    schemaVersion: Literal[1]
    id: Annotated[str, Field(pattern="^[a-z][a-z0-9-]{0,63}$")]
    revision: Annotated[int, Field(ge=1)]
    course: Text
    topic: Text
    title: Text
    goal: Text
    body: Text
    formula: Text
    instruction: Text
    activity: Lab
    check: Check
    private: Editorial

    def public(self):
        return self.model_dump(exclude={"private"})

    def digest(self):
        return hashlib.sha256(
            json.dumps(self.model_dump(), sort_keys=True).encode()
        ).hexdigest()


def catalogue():
    result = {}
    for path in sorted((ROOT / "content").glob("*.json")):
        lesson = Lesson.model_validate_json(path.read_bytes())
        if path.stem != lesson.id or lesson.id in result:
            raise ValueError(f"Invalid ID in {path.name}")
        result[lesson.id] = lesson
    if not result:
        raise ValueError("Empty catalogue")
    return result
