import os
import tempfile
import unittest
from pathlib import Path
from uuid import uuid4

temp = tempfile.TemporaryDirectory()
os.environ["DATABASE_URL"] = "sqlite:///" + (Path(temp.name) / "test.db").as_posix()
from alembic.config import Config
from alembic import command
from fastapi.testclient import TestClient
from apps.api.main import app, lessons
from apps.api.db import engine
from apps.api.content import Lesson
from pydantic import ValidationError


def setUpModule():
    command.upgrade(Config("alembic.ini"), "head")


def tearDownModule():
    command.downgrade(Config("alembic.ini"), "base")
    engine.dispose()
    temp.cleanup()


def register():
    client = TestClient(app, headers={"x-academy": "1"})
    creds = {"name": "u" + uuid4().hex[:16], "password": uuid4().hex}
    assert client.post("/api/auth/register", json=creds).status_code == 200
    return client, creds


class Academy(unittest.TestCase):
    def test_public_contract(self):
        client = TestClient(app)
        self.assertEqual(client.get("/api/health").status_code, 200)
        result = client.get("/api/catalogue").json()
        self.assertTrue(
            all("private" not in x and "answer" not in x["check"] for x in result)
        )
        self.assertEqual(client.get("/api/me").status_code, 401)
        self.assertEqual(client.post("/api/logout").status_code, 403)

    def test_validation(self):
        draft = lessons["motion"].model_dump()
        for limit in [0, 20, 49]:
            draft["activity"]["controls"][0]["max"] = limit
            with self.assertRaises(ValidationError):
                Lesson.model_validate(draft)

    def test_isolation_and_resume(self):
        a, creds = register()
        b, _ = register()
        url = "/api/checkpoints/motion"
        body = dict(x=0, y=8, step=1, note="My result", revision=1, version=0)
        self.assertEqual(a.put(url, json=body).json(), {"version": 1})
        self.assertEqual(a.put(url, json=body).status_code, 409)
        self.assertEqual(a.put(url, json=dict(body, version=1, y=0)).status_code, 422)
        self.assertEqual(
            a.put(url, json=dict(body, version=1, revision=2)).status_code, 409
        )
        self.assertEqual(b.get("/api/me").json()["saved"], {})
        a.post("/api/logout")
        self.assertEqual(a.get("/api/me").status_code, 401)
        other = TestClient(app, headers={"x-academy": "1"})
        self.assertEqual(other.post("/api/auth/login", json=creds).status_code, 200)
        self.assertEqual(
            other.get("/api/me").json()["saved"]["motion"]["note"], "My result"
        )

    def test_grading(self):
        a, _ = register()
        b, _ = register()
        body = dict(request_id=str(uuid4()), revision=1, answer=20)
        url = "/api/attempts/motion"
        for _ in range(2):
            self.assertFalse(a.post(url, json=body).json()["correct"])
        self.assertEqual(a.post(url, json=dict(body, answer=4)).status_code, 409)
        self.assertTrue(
            a.post(
                url, json=dict(body, answer=4, request_id=str(uuid4()), assisted=True)
            ).json()["correct"]
        )
        self.assertEqual(len(a.get("/api/me").json()["results"]), 2)
        self.assertEqual(b.get("/api/me").json()["results"], [])


if __name__ == "__main__":
    unittest.main()
