"""Disposable CI stack only. Restore into a new database, never the source."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from urllib.request import urlopen
from uuid import uuid4
import json
import os

if os.environ.get("GITHUB_ACTIONS") != "true":
    raise SystemExit("CI stack required")


def read(_):
    with urlopen("http://127.0.0.1:3000/api/courses",timeout=15) as response:
        assert len(json.load(response))>=4


with ThreadPoolExecutor(max_workers=50) as pool:
    list(pool.map(read,range(50)))
print("50 catalogue requests completed")

base=["docker","compose","exec","-T","db"]
target="restore_"+uuid4().hex
query="select (select count(*) from learners),(select count(*) from attempts),(select count(*) from enrolments),(select count(*) from mocks),(select count(*) from tutor_turns)"


def counts(db):
    return run(base+["psql","-U","academy","-d",db,"-Atc",query],capture_output=True,check=True).stdout


with TemporaryDirectory() as folder:
    archive=Path(folder)/"backup"
    with archive.open("wb") as f:
        run(base+["pg_dump","-U","academy","-Fc","academy"],stdout=f,check=True)
    run(base+["createdb","-U","academy",target],check=True)
    with archive.open("rb") as f:
        run(base+["pg_restore","-U","academy","--exit-on-error","-d",target],stdin=f,check=True)
    original=counts("academy")
    assert all(int(x)>0 for x in original.split(b"|"))
    assert original==counts(target)
    print("Restored row counts match for learners, attempts, enrolments, mocks and tutor turns")
