import os
import tempfile
import unittest
from unittest.mock import patch
from concurrent.futures import ThreadPoolExecutor
from sqlalchemy import select
from pathlib import Path
from uuid import uuid4

temp = tempfile.TemporaryDirectory()
os.environ["DATABASE_URL"] = "sqlite:///" + (Path(temp.name) / "test.db").as_posix()
from alembic.config import Config
from alembic import command
from fastapi.testclient import TestClient
from apps.api.main import app, lessons
from apps.api.db import engine
from apps.api.schema_v1 import users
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
    @patch.dict(os.environ, TUTOR_PROVIDER="demo")
    def test_tutor_quota(self):
        a, _ = register()
        b, _ = register()
        url = "/api/tutor/motion"
        body = dict(
            request_id=str(uuid4()),
            provider="demo",
            revision=1,
            step=1,
            x=10,
            y=2,
            question="Try what?",
        )
        self.assertEqual(
            TestClient(app, headers={"x-academy": "1"})
            .post(url, json=body)
            .status_code,
            401,
        )
        for invalid in [dict(question=" "), dict(note="private"), dict(y=0)]:
            self.assertEqual(a.post(url, json={**body, **invalid}).status_code, 422)
        self.assertEqual(a.post(url, json=dict(body, revision=4)).status_code, 409)
        first = a.post(url, json=body).json()
        self.assertEqual(first["remaining"], 4)
        self.assertEqual(a.post(url, json=body).json(), first)
        self.assertEqual(a.post(url, json=dict(body, x=20)).status_code, 409)
        self.assertEqual(b.get("/api/tutor").json()["remaining"], 5)
        for _ in range(3):
            self.assertEqual(
                a.post(url, json=dict(body, request_id=str(uuid4()))).status_code, 200
            )

        def run(_):
            return a.post(url, json=dict(body, request_id=str(uuid4()))).status_code

        with ThreadPoolExecutor(2) as pool:
            codes = list(pool.map(run, range(2)))
        self.assertEqual(codes.count(200), 1)
        self.assertIn(next(c for c in codes if c != 200), [409, 402])
        self.assertEqual(run(0), 402)
        self.assertEqual(a.post(url, json=body).json()["remaining"], 0)

    @patch.dict(
        os.environ,
        TUTOR_PROVIDER="openmaic",
        OPENMAIC_AGENT_ID="teacher",
        OPENMAIC_URL="http://classroom",
        TUTOR_LEARNER_IDS="",
    )
    @patch("apps.api.providers.post")
    def test_classroom(self, post):
        a, creds = register()
        b, _ = register()
        url = "/api/tutor/motion"
        body = dict(
            request_id=str(uuid4()),
            provider="openmaic",
            revision=1,
            step=2,
            x=10,
            y=2,
            question="Help?",
        )
        self.assertEqual(a.post(url, json=body).status_code, 403)
        with engine.connect() as db:
            os.environ["TUTOR_LEARNER_IDS"] = str(
                db.scalar(select(users.c.id).filter_by(name=creds["name"]))
            )
        self.assertEqual(b.get("/api/tutor").json()["provider"], "off")
        a.post(
            "/api/attempts/motion",
            json=dict(request_id=str(uuid4()), revision=1, answer=99),
        )
        delta = b'data: {"type":"text_delta","data":{"content":"Compare units"}}\n\n'
        post.return_value = delta
        self.assertEqual(a.post(url, json=body).status_code, 503)
        self.assertEqual(a.get("/api/tutor").json()["remaining"], 5)
        post.return_value = delta + b'data: {"type":"done","data":{}}\n\n'
        result = a.post(url, json=dict(body, request_id=str(uuid4()))).json()
        self.assertEqual(result["reply"], "Compare units")
        endpoint, payload, _ = post.call_args.args
        self.assertEqual(endpoint, "http://classroom/api/chat/pi")
        self.assertEqual(
            payload["storeState"]["quizResults"]["answers"]["check"], "99.0"
        )
        for forbidden in [creds["name"], "private", "note", "password"]:
            self.assertNotIn(forbidden, str(payload))

    @patch.dict(
        os.environ,
        TUTOR_PROVIDER="deepseek",
        DEEPSEEK_MODEL="test",
        DEEPSEEK_API_KEY="dummy",
    )
    @patch("apps.api.providers.post")
    def test_direct(self, post):
        a, creds = register()
        with engine.connect() as db:
            os.environ["TUTOR_LEARNER_IDS"] = str(
                db.scalar(select(users.c.id).filter_by(name=creds["name"]))
            )

        def ask():
            return a.post(
                "/api/tutor/motion",
                json=dict(
                    request_id=str(uuid4()),
                    provider="deepseek",
                    revision=1,
                    step=0,
                    x=10,
                    y=2,
                    question="Help?",
                ),
            )

        post.return_value = b'{"choices":[{"finish_reason":"stop","message":{"content":"Hi"}}],"usage":{"total_tokens":42}}'
        self.assertEqual(ask().json()["remaining"], 4)
        post.side_effect = TimeoutError("dummy")
        for _ in range(7):
            r = ask()
            self.assertEqual(r.status_code, 503)
            self.assertNotIn("dummy", r.text)
        self.assertEqual(ask().status_code, 402)
        self.assertEqual(post.call_count, 8)
        self.assertEqual(a.get("/api/tutor").json()["remaining"], 4)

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
