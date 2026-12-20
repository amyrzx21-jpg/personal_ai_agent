from app.services.memory_manager import get_connection

from app.services.profile_history import (
    initialize_history,
    save_profile_change
)


def initialize_profile():

    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS user_profile (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category TEXT NOT NULL,
                profile_key TEXT NOT NULL,
                profile_value TEXT NOT NULL,
                UNIQUE(category, profile_key)
            )
        """)

    initialize_history()


def save_profile(category, key, value):

    with get_connection() as connection:

        # 1. Retrieve existing value
        cursor = connection.execute("""
            SELECT profile_value
            FROM user_profile
            WHERE category = ? AND profile_key = ?
        """, (category, key))

        row = cursor.fetchone()

        # 2. Record changes only if value already exists
        if row is not None:

            old_value = row[0]

            if old_value != value:
                save_profile_change(
                    category,
                    key,
                    old_value,
                    value
                )

        # 3. Insert or update profile
        connection.execute("""
            INSERT INTO user_profile (
                category,
                profile_key,
                profile_value
            )
            VALUES (?, ?, ?)

            ON CONFLICT(category, profile_key)
            DO UPDATE SET
                profile_value = excluded.profile_value
        """, (category, key, value))


def get_profile(category=None):

    with get_connection() as connection:

        if category:
            cursor = connection.execute("""
                SELECT category, profile_key, profile_value
                FROM user_profile
                WHERE category = ?
            """, (category,))

        else:
            cursor = connection.execute("""
                SELECT category, profile_key, profile_value
                FROM user_profile
            """)

        rows = cursor.fetchall()

    profile = []

    for category, key, value in rows:
        profile.append({
            "category": category,
            "key": key,
            "value": value
        })

    return profile