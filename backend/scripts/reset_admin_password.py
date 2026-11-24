"""Reset one local NetPulse admin password without exposing the password."""

from getpass import getpass
from pathlib import Path
import sqlite3

from argon2 import PasswordHasher


DATABASE = Path(__file__).resolve().parents[1] / "data" / "netpulse.db"
USERNAME = "ikii"


def main() -> None:
    password = getpass(f"New password for {USERNAME} (minimum 12 characters): ")
    confirmation = getpass("Repeat new password: ")
    if len(password) < 12:
        raise SystemExit("Password must contain at least 12 characters.")
    if password != confirmation:
        raise SystemExit("Passwords do not match.")

    password_hash = PasswordHasher().hash(password)
    with sqlite3.connect(DATABASE) as connection:
        cursor = connection.execute(
            "UPDATE users SET password_hash = ? WHERE username = ?",
            (password_hash, USERNAME),
        )
        if cursor.rowcount != 1:
            raise SystemExit(f"User {USERNAME!r} was not found in {DATABASE}.")
        connection.commit()

    print(f"Password for {USERNAME} was reset. Existing project data was preserved.")


if __name__ == "__main__":
    main()
