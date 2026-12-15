from typing import Annotated
from pydantic import Field
from .content import ROOT, Strict, Text

Slug = Annotated[str, Field(pattern="^[a-z][a-z0-9-]{0,63}$")]


class Entry(Strict):
    id: Slug
    revision: int = Field(ge=1)
    preview: bool


class Module(Strict):
    title: Text
    lessons: list[Entry] = Field(min_length=1)


class Course(Strict):
    id: Slug
    title: Text
    revision: int = Field(ge=1)
    track: Text
    prerequisite: Text
    description: Text
    modules: list[Module] = Field(min_length=1)

    def entries(self):
        return [entry for module in self.modules for entry in module.lessons]

    def outline(self, lessons):
        result = self.model_dump()
        for module in result["modules"]:
            for entry in module["lessons"]:
                lesson = lessons[entry["id"]]
                entry.update(
                    title=lesson.title, goal=lesson.goal, kind=lesson.activity.kind
                )
        return result


def curriculum(lessons, folder=ROOT / "content" / "courses"):
    courses, access = {}, {}
    for path in sorted(folder.glob("*.json")):
        course = Course.model_validate_json(path.read_bytes())
        if course.id != path.stem or course.id in courses:
            raise ValueError("Invalid course ID")
        courses[course.id] = course
        entries = course.entries()
        if not entries[0].preview or any(e.preview for e in entries[1:]):
            raise ValueError("Only the first lesson may be a preview")
        for entry in entries:
            lesson = lessons.get(entry.id)
            if (
                not lesson
                or lesson.course != course.title
                or lesson.revision != entry.revision
                or entry.id in access
            ):
                raise ValueError(f"Duplicate or invalid lesson reference {entry.id}")
            access[entry.id] = None if entry.preview else course.id
    if set(access) != set(lessons):
        raise ValueError("All published lessons require a course")
    return courses, access
