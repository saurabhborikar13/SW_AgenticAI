import tools

def run_agent():
    print("Tool-Using Agent is active. (Type 'exit' to quit)")

    while True:
        user_input = input("\nYou: ").lower()
        if user_input == "exit":
            break

        # Decision Logic for Tool Selection
        if "calculate" in user_input:
            expr = user_input.replace("calculate", "").strip()
            result = tools.calculator(expr)
            print(f"Agent [Tool: Calculator]: {result}")

        elif "weather in" in user_input:
            city = user_input.split("weather in")[-1].strip()
            result = tools.get_weather(city)
            print(f"Agent [Tool: Weather]: {result}")

        elif "summarize" in user_input:
            content = user_input.replace("summarize", "").strip()
            result = tools.text_summarizer(content)
            print(f"Agent [Tool: Summarizer]: {result}")

        else:
            print("Agent: I don't have a tool for that request yet.")

if __name__ == "__main__":
    run_agent()