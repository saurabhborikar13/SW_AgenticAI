import datetime

def input_handler():
    """Takes user input from the console."""
    return input("You: ").lower()

def decision_logic(user_input):
    """Identifies intent using keyword matching."""
    if "calculate" in user_input:
        return "calculate"
    elif "date" in user_input:
        return "get_date"
    elif "hello" in user_input or "hi" in user_input:
        return "greeting"
    else:
        return "unknown"

def action_execution(intent, user_input):
    """Performs an action based on the identified intent."""
    if intent == "calculate":
        # Simple logic to extract numbers from "calculate 2 + 3"
        try:
            expression = user_input.replace("calculate", "").strip()
            result = eval(expression) # Evaluates the math
            print(f"Agent: The result is {result}")
        except:
            print("Agent: I couldn't calculate that. Please use format like 'calculate 5 + 5'")
            
    elif intent == "get_date":
        today = datetime.date.today()
        print(f"Agent: Today's date is {today}")
        
    elif intent == "greeting":
        print("Agent: Hello! I am your rule-based assistant. How can I help you today?")
        
    else:
        print("Agent: I'm sorry, I don't understand that command yet.")

# Main Loop
print("Rule-Based Agent is running... (Type 'exit' to stop)")
while True:
    query = input_handler()
    if query == 'exit':
        break
    
    intent = decision_logic(query)
    action_execution(intent, query)