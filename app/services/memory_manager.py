import sqlite3
from pathlib import Path
import re
DB_PATH = Path(__file__).resolve().parents[2] / "data"/"memory.db"

def get_connection():
    DB_PATH.parent.mkdir(parents= True, exist_ok= True)
    return sqlite3.connect(DB_PATH)

def initialize_memory():
    with get_connection() as connection:
        connection.execute("""
 CREATE TABLE IF NOT EXISTS conversations ( 
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    role TEXT NOT NULL,
     message TEXT NOT NULL,
     timestamp DATETIME DEFAULT CURRENT_TIMESTAMP  )""")

def save_message(role,message):
    with get_connection() as connection:
        connection.execute(
            """
  INSERT INTO conversations (role, message) 
  VALUES(? , ?)""",(role, message)
        )

def get_recent_messages(limit= 10):
    with get_connection() as connection:
        cursor = connection.execute(
            """
  SELECT role, message
  FROM conversations
  ORDER BY id DESC
  LIMIT ? """ ,(limit,)
 )
        rows= cursor.fetchall()
    messages =[]
    for role, message in reversed(rows):
        messages.append({
            "role" :role,
            "content": message
        })
    return messages 

def search_message(keyword, limit=5):

    # 1. Extract words from the user's message
    words = re.findall(r"\w+", keyword.lower())

    # 2. Remove common words
    stopwords = {
        "من", "از", "به", "را", "چه", "چی", "چیه",
        "در", "با", "برای", "این", "اون", "که",
        "و", "یا", "هست", "بود", "دارم",
        "what", "is", "my", "the", "do", "i",
        "you", "are", "a", "an", "of", "to"
    }

    keywords = list(dict.fromkeys(
        word for word in words
        if len(word) > 1 and word not in stopwords
    ))[:8]

    if not keywords:
        return []

    # 3. Build SQL search conditions
    conditions = " OR ".join(
        ["message LIKE ?" for _ in keywords]
    )

    params = [f"%{word}%" for word in keywords]
    params.append(limit)

    # 4. Search database
    with get_connection() as connection:
        cursor = connection.execute(
            f"""
            SELECT role, message
            FROM conversations
            WHERE {conditions}
            ORDER BY id DESC
            LIMIT ?
            """,
            params
        )

        rows = cursor.fetchall()

    # 5. Format results
    result = []

    for role, message in reversed(rows):
        result.append({
            "role": role,
            "content": message
        })

    return result

