import sys
import os
# Add current directory to path so it can find 'app'
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.classifier import classify_intent
from app.router import route_and_respond
from app.logger import log_interaction

def main():
    print("Gemini Router Started. Type 'exit' to quit.")
    
    while True:
        user_input = input("\nUser: ")
        if user_input.lower() == 'exit':
            break
            
        intent_data = classify_intent(user_input)
        print(f"Intent: {intent_data['intent']}")
        
        final_response = route_and_respond(user_input, intent_data)
        print(f"Response: {final_response}")
        
        log_interaction(user_input, intent_data, final_response)

if __name__ == "__main__":
    main()