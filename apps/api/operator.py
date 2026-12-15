"""Private pilot operations. Run inside the API container."""

import argparse, json
from sqlalchemy import select, update
from .db import engine
from .schema_v4 import mocks, orders
from .commerce import settle


def main():
    p = argparse.ArgumentParser()
    cmd = p.add_subparsers(dest="command", required=True)
    cmd.add_parser("pending")
    event = cmd.add_parser("order")
    event.add_argument("id")
    event.add_argument("amount", type=int)
    event.add_argument("event", choices=["paid", "cancelled", "refunded"])
    decision = cmd.add_parser("resolve")
    decision.add_argument("id")
    decision.add_argument("message")
    args = p.parse_args()
    if args.command == "order":
        settle(args.id, args.amount, args.event)
        return
    with engine.begin() as db:
        if args.command == "pending":
            for table, condition in [
                (mocks, mocks.c.challenge.is_not(None) & mocks.c.decision.is_(None)),
                (orders, orders.c.status == "pending"),
            ]:
                for row in db.execute(select(table).where(condition)).mappings():
                    print(json.dumps(dict(row)))
        else:
            if not 1 <= len(args.message.strip()) <= 600:
                p.error("Provide a short decision")
            r = db.execute(
                update(mocks)
                .filter_by(id=args.id, decision=None)
                .where(mocks.c.challenge.is_not(None))
                .values(decision=args.message.strip())
            )
            if not r.rowcount:
                p.error("No open dispute")


if __name__ == "__main__":
    main()
