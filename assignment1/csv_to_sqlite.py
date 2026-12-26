import csv
import sqlite3
import sys
from pathlib import Path

USER_CSV = Path(__file__).with_name("sample_users.csv")
USER_DB = Path(__file__).with_name("users.db")


def load_users(csv_path):
    good_users = []
    bad_lines = []

    with open(csv_path, newline="", encoding="utf-8-sig") as csv_data:
        csv_reader = csv.DictReader(csv_data)
        csv_columns = csv_reader.fieldnames or []
        if "name" not in csv_columns or "email" not in csv_columns:
            raise ValueError("the CSV needs 'name' and 'email' columns")

        for one_line in csv_reader:
            user_name = (one_line["name"] or "").strip()
            user_email = (one_line["email"] or "").strip().lower()
            if user_name != "" and "@" in user_email:
                good_users.append((user_name, user_email))
            else:
                bad_lines.append(csv_reader.line_num)

    return good_users, bad_lines


def insert_users(user_conn, good_users):
    user_conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
        """
    )

    old_changes = user_conn.total_changes
    user_conn.executemany(
        """
        INSERT INTO users (name, email) VALUES (?, ?)
        ON CONFLICT (email) DO NOTHING
        """,
        good_users,
    )
    user_conn.commit()
    return user_conn.total_changes - old_changes


def main():
    if len(sys.argv) > 1:
        csv_path = sys.argv[1]
    else:
        csv_path = USER_CSV

    try:
        good_users, bad_lines = load_users(csv_path)
    except (OSError, ValueError) as csv_error:
        sys.exit(f"Could not read the CSV: {csv_error}")

    user_conn = sqlite3.connect(USER_DB)
    try:
        new_count = insert_users(user_conn, good_users)
        user_total = user_conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    finally:
        user_conn.close()

    repeat_count = len(good_users) - new_count
    print(f"Added: {new_count}")
    print(f"Duplicates: {repeat_count}")
    print(f"Skipped (no name or bad email): {len(bad_lines)}, on lines {bad_lines}")
    print(f"Total in {USER_DB.name}: {user_total}")


if __name__ == "__main__":
    main()
