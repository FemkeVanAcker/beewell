"""Database connection: engine, session factory and base class for models."""

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from beewell.config import settings

# The engine manages the connections to PostgreSQL. It only really connects
# the first time a query runs, so importing this module never needs a database.
# pool_pre_ping: test a connection before using it, so a connection the server
# has quietly closed is replaced instead of causing an error.
engine = create_engine(settings.database_url, pool_pre_ping=True)

# Factory for sessions. Use one short session per piece of work:
#     with SessionLocal() as session:
#         ...
# expire_on_commit=False: objects stay readable after commit, which the UI
# needs when it shows data it has just saved.
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)


class Base(DeclarativeBase):
    """Base class for all database models (tables)."""
