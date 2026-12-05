"""User account: one row per person who can log in."""

import uuid
from datetime import datetime

from sqlalchemy import DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column

from beewell.db import Base


class User(Base):
    """A BeeWell account."""

    __tablename__ = "users"

    # Random UUID instead of 1, 2, 3...: does not reveal how many users there are
    # and cannot be guessed. Python makes it when a User is created.
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    # 320 characters is the longest an email address can be.
    # unique + index: no two accounts with the same email, and fast lookup at login.
    email: Mapped[str] = mapped_column(String(320), unique=True, index=True)
    # What BeeWell calls you in greetings. A nickname is fine, no legal name needed.
    display_name: Mapped[str] = mapped_column(String(50))
    # Never the password itself, only the Argon2 hash of it (step 3).
    password_hash: Mapped[str] = mapped_column(String(255))
    # Filled in by PostgreSQL itself when the row is inserted, with time zone.
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    def __repr__(self) -> str:
        """Show the user in logs and the debugger, without the password hash."""
        return f"<User id={self.id} email={self.email!r}>"
