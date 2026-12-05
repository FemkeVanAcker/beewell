"""All database models.

Importing this package registers every model on ``Base.metadata``, which is
the list of tables Alembic compares with the database. Add each new model here.
"""

from beewell.models.user import User

__all__ = ["User"]
