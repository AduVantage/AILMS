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
    def test_mock_deadline(self):
        a, _ = register()
        b, _ = register()
        url = "/api/mock/physics/1"
        a.put("/api/courses/physics/enrol/1")
        self.assertEqual(b.post(url + "/start").status_code, 403)
        first = a.post(url + "/start").json()
        self.assertEqual(a.post(url + "/start").json()["id"], first["id"])
        body = dict(id=first["id"], answers=dict(motion=4, traction=27))
        with patch(
            "apps.api.review.time.time", return_value=__import__("time").time() + 400
        ):
            self.assertEqual(a.post(url + "/submit", json=body).status_code, 409)
        result = a.post(url + "/submit", json=body).json()
        self.assertTrue(all(q["correct"] for q in result["review"]))
        body["answers"]["motion"] = 0
        self.assertEqual(a.post(url + "/submit", json=body).json(), result)
        self.assertEqual(
            a.post(url + "/challenge", json={"message": "Check units"}).status_code, 200
        )

    @patch.dict(os.environ, SANDBOX_COURSES="analytics")
    def test_sandbox_checkout(self):
        from apps.api.commerce import settle

        a, _ = register()
        b, _ = register()
        url = "/api/courses/analytics/checkout/1"
        self.assertEqual(a.put("/api/courses/analytics/enrol/1").status_code, 403)
        oid = a.put(url).json()["id"]
        self.assertEqual(a.put(url).json()["id"], oid)
        self.assertEqual(b.get("/api/account").json()["orders"], [])
        with self.assertRaises(ValueError):
            settle(oid, 1, "paid")
        for _ in range(2):
            settle(oid, 100, "paid")
        self.assertEqual(a.get("/api/me").json()["enrolled"], ["analytics"])
        settle(oid, 100, "refunded")
        self.assertEqual(a.get("/api/me").json()["enrolled"], [])
        with self.assertRaises(ValueError):
            settle(oid, 100, "paid")
        settle(b.put(url).json()["id"], 100, "cancelled")
        self.assertEqual(b.get("/api/me").json()["enrolled"], [])

    def test_enrolment_and_access(self):
        a, creds = register()
        b, _ = register()
        guest = TestClient(app)
        url = "/api/lessons/traction?revision=1"
        self.assertEqual(guest.get(url).status_code, 401)
        self.assertEqual(guest.get("/api/lessons/motion?revision=1").status_code, 200)
        for path in ["courses", "catalogue"]:
            self.assertNotIn(lessons["traction"].body, guest.get("/api/" + path).text)
        for path, payload, method in [
            ("attempts", dict(answer=27, request_id=str(uuid4())), "POST"),
            (
                "tutor",
                dict(
                    provider="demo",
                    request_id=str(uuid4()),
                    step=1,
                    x=10,
                    y=4,
                    question="Force?",
                ),
                "POST",
            ),
            ("checkpoints", dict(step=0, x=10, y=4, note="", version=0), "PUT"),
        ]:
            self.assertEqual(
                b.request(
                    method, "/api/" + path + "/traction", json=dict(payload, revision=1)
                ).status_code,
                403,
            )
        enrol = "/api/courses/physics/enrol/"
        self.assertEqual(a.put(enrol + "2").status_code, 409)
        for _ in range(2):
            self.assertEqual(a.put(enrol + "1").json()["enrolled"], ["physics"])
        self.assertEqual(a.get("/api/lessons/pricing?revision=1").status_code, 403)
        self.assertEqual(b.get(url).status_code, 403)
        self.assertEqual(b.get("/api/me").json()["enrolled"], [])
        fresh = TestClient(app, headers={"x-academy": "1"})
        fresh.post("/api/auth/login", json=creds)
        self.assertEqual(fresh.get(url).json(), lessons["traction"].public())
        fresh.post(
            "/api/attempts/traction",
            json=dict(answer=27, revision=1, request_id=str(uuid4())),
        )
        self.assertTrue(a.get("/api/me").json()["results"][0]["correct"])

    def test_resource_coverage(self):
        from apps.api.main import courses
        from apps.studio.planning import Pack, briefs

        source = dict(
            title="Reference only",
            rights="link-only",
            reference="https://example.org",
            lessons=["motion"],
        )
        pack = Pack.model_validate_json(Path("resources/physics.json").read_bytes())
        pack = Pack.model_validate(
            dict(course="physics", sources=[*pack.sources, source])
        )
        plan = briefs(courses["physics"], pack, lessons)
        self.assertEqual([x["lesson"] for x in plan], ["motion", "traction"])
        self.assertNotIn("Reference only", str(plan))
        pack.sources.pop(0)
        with self.assertRaises(ValueError):
            briefs(courses["physics"], pack, lessons)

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
