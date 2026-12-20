from app.services.user_profile import (
    initialize_profile,
    save_profile,
    get_profile
)

from app.services.profile_history import (
    get_profile_history
)


initialize_profile()

# 1. Set a test value
save_profile(
    "preferences",
    "test_food",
    "Pizza"
)

# 2. Change the value
save_profile(
    "preferences",
    "test_food",
    "Sushi"
)

# 3. Save the same value again
save_profile(
    "preferences",
    "test_food",
    "Sushi"
)

# 4. Check current profile
print("\nCURRENT PROFILE:")

for item in get_profile("preferences"):
    if item["key"] == "test_food":
        print(item)

# 5. Check history
print("\nCHANGE HISTORY:")

history = get_profile_history(
    "preferences",
    "test_food"
)

for item in history:
    print(item)