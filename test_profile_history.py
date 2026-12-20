from app.services.profile_history import (
    initialize_history,
    save_profile_change,
    get_profile_history
)

# 1. Initialize history database
initialize_history()

# 2. Simulate a profile update
save_profile_change(
    "preferences",
    "food_preference",
    "Pizza",
    "Sushi"
)

# 3. Retrieve history
history = get_profile_history(
    "preferences",
    "food_preference"
)

print("\nPROFILE CHANGE HISTORY:")

for item in history:
    print(item)