import logging
import requests
from openai import OpenAI

# 1. Setup Client (Using Groq/OpenAI compatible backend)
client = OpenAI(
    api_key="",
    base_url="https://api.groq.com/openai/v1",
)

# 2. Logging Setup
logging.basicConfig(
    filename="agent_log.txt",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

# 3. Updated Tools
def tool_calculator(query):
    try:
        # Simple extraction of numbers/operators
        import re
        expression = "".join(re.findall(r'[0-9\+\-\*\/\(\)\.]', query))
        return f"Calculation Result: {eval(expression)}"
    except:
        return "Calculation Error: Please provide a valid math expression."

def tool_weather(query):
    # Using your OpenWeatherMap logic or a mock for Assignment 3
    # For a quick fix, let's assume it extracts the city name
    return f"Weather Tool: Fetching data for the location mentioned in: '{query}'"

def tool_summarizer(query):
    return f"Summarizer Tool: Here is a condensed version of your input: '{query[:50]}...'"

# Updated Tool Registry
tools = {
    "calculator": tool_calculator,
    "weather": tool_weather,
    "summarizer": tool_summarizer
}

# 4. Modified LLM Decision Logic
def select_tool(query):
    # The prompt now includes the 3 specific tools
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": """
                You are a tool selection AI. 
                Available tools:
                1. calculator -> for math, numbers, and arithmetic.
                2. weather -> for climate, temperature, or city weather.
                3. summarizer -> for shortening text or explaining something briefly.

                Reply with ONLY one word from the list above.
                """
            },
            {"role": "user", "content": query}
        ]
    )

    tool = response.choices[0].message.content.strip().lower()
    
    # Validation
    if tool not in tools:
        # Default to summarizer if the LLM gets confused
        tool = "summarizer"

    return tool

# 5. Agent Function (Remains mostly same)
def agent(query):
    logging.info(f"Input: {query}")
    selected_tool = select_tool(query)
    logging.info(f"Selected Tool: {selected_tool}")

    output = tools[selected_tool](query)
    logging.info(f"Output: {output}")
    return output

# 6. Main Loop
if __name__ == "__main__":
    print("---- Assignment 3: Tool Classification Agent ----")
    while True:
        user_query = input("\nYou: ")
        if user_query.lower() in ["exit", "quit"]: break
        
        result = agent(user_query)
        print(f"Agent ({select_tool(user_query)}): {result}")