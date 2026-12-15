"""Generate private workstation credentials once. Do not print them."""

import os
import secrets
from pathlib import Path

HOME = Path(os.getenv("FACTORY_HOME", ".factory"))
ROLES = ("author", "reviewer", "publisher")


def initialize(folder):
    folder.mkdir(parents=True, exist_ok=True, mode=0o700)
    for name in (*ROLES, "release"):
        with (folder / name).open("x", encoding="utf8") as f:
            f.write(secrets.token_hex(32))
        (folder / name).chmod(0o600)


if __name__ == "__main__":
    initialize(HOME)
    print("Created private credentials in", HOME.resolve())
