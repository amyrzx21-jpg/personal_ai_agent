import json
import re

from app.services.llm_service import get_response

from app.services.user_profile import (
    initialize_profile,
    save_profile,
    get_profile
)


ALLOWED_CATEGORIES = {
    "preferences",
    "goals",
    "projects",
    "skills"
}


KEY_ALIASES = {
    "favorite_food": "food_preference",
    "preferred_food": "food_preference",
    "food_preferences": "food_preference",
    "favorite_genre": "music_genre",
    "music_style": "music_genre",
    "programming_language_preference": "programming_language",
    "career_goal": "career"
}


def normalize_key(key):

    key = key.strip().lower()

    return KEY_ALIASES.get(key, key)


def extract_and_save_profile(message):

    if not isinstance(message, str) or not message.strip():
        return []

    initialize_profile()

    # 1. Retrieve existing profile
    existing_profile = get_profile()

    profile_context = json.dumps(
        existing_profile,
        ensure_ascii=False,
        indent=2
    )

    # 2. Build extraction prompt
    extraction_prompt = f"""
You are a user profile information extractor.

Your task is to extract useful, stable information
from the user's latest message.

EXISTING USER PROFILE:
{profile_context}

ALLOWED CATEGORIES:
- preferences
- goals
- projects
- skills

STANDARD KEYS:
- food_preference
- music_genre
- programming_language
- career

RULES:

1. Extract only information explicitly stated by the user.
2. Never invent or infer personal facts.
3. Ignore temporary or unimportant statements.
4. Do not extract sensitive personal information.
5. If the user corrects an existing profile value,
   reuse the exact same category and key.
6. Never create a new key for an existing concept.
7. Do not change unrelated profile information.
8. If no useful information exists, return [].
9. Return ONLY valid JSON.

EXAMPLE:

Existing profile:
[
    {{
        "category": "preferences",
        "key": "food_preference",
        "value": "Pizza"
    }}
]

New user message:
Actually, I prefer Sushi instead of Pizza.

Expected output:
[
    {{
        "category": "preferences",
        "key": "food_preference",
        "value": "Sushi"
    }}
]

USER'S LATEST MESSAGE:
{message}
"""

    # 3. Call LLM
    response = get_response(extraction_prompt, history=[])

    print("\nRAW LLM RESPONSE:")
    print(response)

    if not response:
        return []

    if response.startswith("Sorry,"):
        return []

    # 4. Parse JSON
    match = re.search(r"\[[\s\S]*\]", response)

    if not match:
        return []

    try:
        extracted_data = json.loads(match.group(0))

    except json.JSONDecodeError:
        return []

    if not isinstance(extracted_data, list):
        return []

    # 5. Validate and save
    saved_items = []

    for item in extracted_data:

        if not isinstance(item, dict):
            continue

        category = item.get("category")
        key = item.get("key")
        value = item.get("value")

        if category not in ALLOWED_CATEGORIES:
            continue

        if not isinstance(key, str):
            continue

        if not isinstance(value, str):
            continue

        key = normalize_key(key)
        value = value.strip()

        if not re.fullmatch(r"[a-z0-9_]{1,60}", key):
            continue

        if not value or len(value) > 250:
            continue

        save_profile(category, key, value)

        saved_items.append({
            "category": category,
            "key": key,
            "value": value
        })

    return saved_items