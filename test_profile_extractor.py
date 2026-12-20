from app.services.user_profile import (
    initialize_profile,
    get_profile
)

from app.services.profile_extractor import extract_and_save_profile


initialize_profile()

message = """
من به موسیقی Trap علاقه دارم.
هدف بلندمدتم تبدیل شدن به یک AI Solutions Engineer است.
"""

result = extract_and_save_profile(message)

print("\nExtracted facts:")
print(result)

print("\nSaved profile:")
print(get_profile())