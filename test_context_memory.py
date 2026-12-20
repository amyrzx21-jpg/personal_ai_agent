from app.services.user_profile import get_profile

for item in get_profile("preferences"):
    if item ["key"] == "food_preference":
        print(item)
        