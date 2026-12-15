from sqlalchemy import Column, ForeignKey, Integer, String, BigInteger, Table, MetaData
from .schema_v1 import users

metadata = MetaData()
enrolments = Table(
    "enrolments",
    metadata,
    Column("learner", Integer, ForeignKey(users.c.id), primary_key=True),
    Column("course", String(64), primary_key=True),
    Column("revision", Integer, primary_key=True),
    Column("created", BigInteger, nullable=False),
)
