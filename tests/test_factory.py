import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from fastapi.testclient import TestClient
from apps.factory.init import initialize
from apps.factory.server import create
from apps.api.releases import load_releases


class Factory(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        initialize(self.root)
        self.api = TestClient(create(self.root))
        self.assertEqual(self.api.get("/courses").status_code, 401)
        self.login("author")
        self.state = self.api.get("/courses/physics").json()

    def login(self, role):
        self.api.headers["Authorization"] = "Bearer " + (self.root / role).read_text()

    def decision(self, action, status=200):
        version = self.state["history"][0]["id"]
        r = self.api.post(
            f"/decision/physics/{version}/{action}", json={"note": "Reviewed pilot"}
        )
        self.assertEqual(r.status_code, status, r.text[:150])
        if status == 200:
            self.state = r.json()

    def test_release(self):
        draft = self.state["draft"]
        draft["lessons"][0]["body"] += " Test."
        url = "/draft/" + str(self.state["history"][0]["id"])
        self.state = self.api.put(url, json=draft).json()
        self.assertEqual(self.api.put(url, json=draft).status_code, 409)
        self.decision("submit")
        self.decision("approve", 403)
        self.login("reviewer")
        self.decision("return")
        self.login("author")
        draft["lessons"][0]["body"] += " Revised."
        self.state = self.api.put(
            "/draft/" + str(self.state["history"][0]["id"]), json=draft
        ).json()
        self.decision("submit")
        self.login("reviewer")
        self.decision("approve")
        self.decision("publish", 403)
        self.login("publisher")
        self.decision("publish")
        url = "/package/" + str(self.state["history"][0]["id"])
        package = self.api.get(url).json()
        self.assertNotIn("extract", str(package))
        self.login("author")
        self.assertEqual(self.api.get(url).status_code, 403)
        path = self.root / "test.json"
        key = (self.root / "release").read_text()
        path.write_text(json.dumps(package))
        result = load_releases(self.root, key)["physics"]
        self.assertEqual([l.revision for l in result.lessons], [2, 1])
        package["seal"]["publication"]["course"]["description"] = "Changed"
        path.write_text(json.dumps(package))
        with self.assertRaises(ValueError):
            load_releases(self.root, key)

    def test_missing_coverage(self):
        d = self.state["draft"]
        d["resources"]["sources"][0]["lessons"] = ["motion"]
        r = self.api.put("/draft/" + str(self.state["history"][0]["id"]), json=d)
        self.assertEqual(r.status_code, 422)

    @patch.dict("os.environ", FACTORY_LOCAL_MODEL="pilot")
    @patch("apps.factory.server.httpx.Client.post")
    def test_drafting(self, post):
        self.api = TestClient(create(self.root))
        self.login("author")
        post.return_value.json.return_value = {
            "choices": [
                {
                    "finish_reason": "stop",
                    "message": {
                        "content": json.dumps(
                            dict(title="A", goal="B", body="C", instruction="D")
                        )
                    },
                }
            ]
        }
        url = "/suggest/physics/" + str(self.state["history"][0]["id"]) + "/0"
        for _ in range(2):
            self.assertEqual(self.api.request("POST", url).json()["body"], "C")
        self.assertEqual(post.call_count, 1)
        self.assertNotIn("private", str(post.call_args))
