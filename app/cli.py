from app.core import process_message

def start_chat():
    print("=" * 40)
    print("PERSONAL CHEIF OF STAFF ")
    print("=" * 40)
    print("your personal assistant is ready!")
    print("type'exit'to quit.")
    
    while True :
        
        user_input = input("\nYOU: ")
    
        if user_input.lower() == "exit" :
    
            print("agent: goodbye! see you soon.")
    
            break
        response = process_message(user_input)
        print(f"Agent; {response}")