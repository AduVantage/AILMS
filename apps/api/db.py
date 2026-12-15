import os
from sqlalchemy import create_engine

engine = create_engine(
    os.environ.get("DATABASE_URL", "sqlite:///academy.db"), pool_pre_ping=True
)
