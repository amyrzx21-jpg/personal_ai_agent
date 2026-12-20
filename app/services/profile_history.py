from app.services.memory_manager import get_connection


def initialize_history():

    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS profile_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category TEXT NOT NULL,
                profile_key TEXT NOT NULL,
                old_value TEXT NOT NULL,
                new_value TEXT NOT NULL,
                changed_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_profile_change(category, key, old_value, new_value):

    if old_value == new_value:
        return

    with get_connection() as connection:
        connection.execute("""
            INSERT INTO profile_history (
                category,
                profile_key,
                old_value,
                new_value
            )
            VALUES (?, ?, ?, ?)
        """, (category, key, old_value, new_value))


def get_profile_history(category=None, key=None):

    query = """
        SELECT category, profile_key, old_value,
               new_value, changed_at
        FROM profile_history
    """

    conditions = []
    params = []

    if category:
        conditions.append("category = ?")
        params.append(category)

    if key:
        conditions.append("profile_key = ?")
        params.append(key)

    if conditions:
        query += " WHERE " + " AND ".join(conditions)

    query += " ORDER BY id DESC"

    with get_connection() as connection:
        cursor = connection.execute(query, params)
        rows = cursor.fetchall()

    history = []

    for row in rows:
        history.append({
            "category": row[0],
            "key": row[1],
            "old_value": row[2],
            "new_value": row[3],
            "changed_at": row[4]
        })

    return history