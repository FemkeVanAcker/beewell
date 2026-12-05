"""Model tests that do not need a database."""

import beewell.models  # noqa: F401  (registers every model on Base.metadata)
from beewell.db import Base


def test_users_table_is_registered() -> None:
    """Alembic only sees tables that are registered on Base.metadata."""
    users = Base.metadata.tables["users"]
    assert set(users.columns.keys()) == {
        "id",
        "email",
        "display_name",
        "password_hash",
        "created_at",
    }
