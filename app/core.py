from app.services.llm_service import get_response

from app.services.memory_manager import (
    initialize_memory,
    save_message,
    get_recent_messages,
    search_message
)

from app.services.user_profile import (
    initialize_profile,
    get_profile
)

from app.services.profile_extractor import (
    extract_and_save_profile
)


def process_message(message):

    # 1. Initialize databases
    initialize_memory()
    initialize_profile()

    # 2. Retrieve recent conversation history
    history = get_recent_messages(limit=10)

    # 3. Retrieve relevant memories
    relevant_memories = search_message(message, limit=5)

    # 4. Remove duplicate messages
    history_set = {
        (item["role"], item["content"])
        for item in history
    }

    for memory in relevant_memories:
        key = (memory["role"], memory["content"])

        if key not in history_set:
            history.append(memory)
            history_set.add(key)

    # 5. Automatically extract user profile information
    try:
        extracted_facts = extract_and_save_profile(message)

        if extracted_facts:
            print("\nNew profile facts saved:")
            print(extracted_facts)

    except Exception as e:
        print("\nProfile extraction error:", e)

    # 6. Retrieve updated user profile
    profile = get_profile()

    # 7. Convert profile into context
    profile_context = ""

    if profile:
        profile_context = "\n".join(
            f"- {item['category']} | {item['key']}: {item['value']}"
            for item in profile
        )

    # 8. Add profile to history
    if profile_context:
        history.insert(0, {
            "role": "system",
            "content": (
                "Here is the user's saved profile. "
                "Use this information when relevant. "
                "Do not invent personal facts.\n"
                + profile_context
            )
        })

    # 9. Get response from LLM
    try:
        response = get_response(message, history)

    except Exception as e:
        print("\nLLM error:", e)
        return "Connection error. Please check your internet connection and try again."

    if response is None:
        return "Connection error. Please check your internet connection and try again."

    # 10. Save messages
    save_message("user", message)
    save_message("assistant", response)

    return response