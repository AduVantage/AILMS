from sqlalchemy import (
    Column,
    ForeignKey,
    Integer,
    String,
    Text,
    BigInteger,
    Table,
    MetaData,
)

metadata = MetaData()


def owner():
    return Column("learner", Integer, ForeignKey("learners.id"), nullable=False)


users = Table(
    "learners",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String(32), nullable=False, unique=True),
    Column("password", String(180), nullable=False),
)
sessions = Table(
    "sessions",
    metadata,
    owner(),
    Column("digest", String(64), primary_key=True),
    Column("expires", BigInteger, nullable=False),
)
states = Table(
    "checkpoints",
    metadata,
    Column("learner", Integer, ForeignKey("learners.id"), primary_key=True),
    Column("lesson", String(64), primary_key=True),
    Column("revision", Integer, primary_key=True),
    Column("version", Integer, nullable=False),
    Column("payload", Text, nullable=False),
)
attempts = Table(
    "attempts",
    metadata,
    Column("learner", Integer, ForeignKey("learners.id"), primary_key=True),
    Column("request_id", String(36), primary_key=True),
    Column("lesson", String(64), nullable=False),
    Column("revision", Integer, nullable=False),
    Column("payload", Text, nullable=False),
    Column("created", BigInteger, nullable=False),
)
