from sqlalchemy import (
    Column,
    ForeignKey,
    Integer,
    String,
    Text,
    BigInteger,
    Table,
    MetaData,
    UniqueConstraint,
)
from .schema_v1 import users

metadata = MetaData()
turns = Table(
    "tutor_turns",
    metadata,
    Column("learner", Integer, ForeignKey(users.c.id), primary_key=True),
    Column("request_id", String(36), primary_key=True),
    Column("provider", String(16), nullable=False),
    Column("slot", Integer, nullable=False),
    Column("lesson", String(64), nullable=False),
    Column("revision", Integer, nullable=False),
    Column("fingerprint", String(64), nullable=False),
    Column("created", BigInteger, nullable=False),
    Column("status", String(16), nullable=False),
    Column("reply", Text),
    Column("tokens", Integer),
    UniqueConstraint("learner", "provider", "slot"),
)
