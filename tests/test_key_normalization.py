from app.services.profile_extractor import normalize_key

test_keys= [
    "favorite_food",
    "preferred_food",
    "food_performances",
    "favorite_genre",
    "music_style"
]

for key in test_keys:
    print(key, "----->", normalize_key(key))