from typing import Literal
from pydantic import Field, model_validator
from apps.api.content import Strict, Text
from apps.api.courses import Slug


class Resource(Strict):
    title: Text
    rights: Literal["original", "licensed", "public-domain", "link-only"]
    lessons: list[Slug] = Field(min_length=1)
    extract: Text | None = None
    reference: Text | None = None

    @model_validator(mode="after")
    def provenance(self):
        if self.rights != "original" and not self.reference:
            raise ValueError("Record the source and rights evidence")
        if (self.rights == "link-only") != (self.extract is None):
            raise ValueError("Only reusable sources may contain extracts")
        return self


class Pack(Strict):
    course: Slug
    sources: list[Resource] = Field(min_length=1)


def briefs(course, pack, lessons):
    ids = {e.id for e in course.entries()}
    if pack.course != course.id or any(set(s.lessons) - ids for s in pack.sources):
        raise ValueError("Unknown course or lesson in source map")
    result = []
    for entry in course.entries():
        lesson = lessons[entry.id]
        sources = [
            s for s in pack.sources if entry.id in s.lessons and s.rights != "link-only"
        ]
        declared = {(s.title, s.rights) for s in lesson.private.sources}
        if not sources or declared != {(s.title, s.rights) for s in sources}:
            raise ValueError(f"Missing or mismatched source coverage for {entry.id}")
        result.append(
            dict(
                lesson=entry.id,
                revision=entry.revision,
                goal=lesson.goal,
                activity=lesson.activity.kind,
                sources=[
                    s.model_dump(include={"title", "rights", "extract"})
                    for s in sources
                ],
            )
        )
    return result
