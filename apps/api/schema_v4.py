from sqlalchemy import (
    Column,
    ForeignKey,
    Integer,
    String,
    BigInteger,
    Table,
    MetaData,
    Text,
    UniqueConstraint,
)
from .schema_v1 import users

metadata = MetaData()


def scope():
    return [
        Column("learner", Integer, ForeignKey(users.c.id), nullable=False),
        Column("course", String(64), nullable=False),
        Column("revision", Integer, nullable=False),
        UniqueConstraint("learner", "course", "revision"),
    ]


mocks = Table(
    "mocks",
    metadata,
    *scope(),
    Column("id", String(36), primary_key=True),
    Column("deadline", BigInteger, nullable=False),
    Column("submitted", BigInteger),
    Column("review", Text),
    Column("challenge", Text),
    Column("decision", Text),
)
orders = Table(
    "pilot_orders",
    metadata,
    *scope(),
    Column("id", String(36), primary_key=True),
    Column("amount", Integer, nullable=False),
    Column("status", String(12), nullable=False),
    Column("created", BigInteger, nullable=False),
    Column("updated", BigInteger, nullable=False),
)
