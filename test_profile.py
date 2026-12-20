from app.services.user_profile import (
    initialize_profile,
    save_profile,
    get_profile
)

initialize_profile()

from app.services.user_profile import (
    initialize_profile,
    save_profile,
    get_profile
)

initialize_profile()

# First value
save_profile(
    "preferences",
    "food_preference",
    "Pizza"
)

print("First value:")
print(get_profile("preferences"))

# Update value
save_profile(
    "preferences",
    "food_preference",
    "Sushi"
)

print("\nUpdated value:")
print(get_profile("preferences"))