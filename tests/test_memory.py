from app.services.memory_manager import (
    initialize_memory,
    save_message,
    get_recent_messages,
    search_message
)
# initialize databasw
initialize_memory()

# save test message 
save_message("user","My name is amir")
save_message("assistant","Nice to meet you, amir")


results = search_message("amir",limit=3)
print("\nSEARCH RESULTS:")

for item in results:
    print(item)

# # retreive recent message
# history = get_recent_messages(limit= 10)

# for message in history:
#     print(message)