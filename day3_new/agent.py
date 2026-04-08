import logging
import requests
import re
from openai import OpenAI

# 1. Setup Groq/OpenAI Client
client = OpenAI(
    api_key="",
    base_url="https://api.groq.com/openai/v1",
)

# 2. Configuration & Logging
WEATHER_API_KEY = "" 
logging.basicConfig(
    filename="agent_log.txt",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

# 3. Dynamic Tools
def tool_calculator(query):
    try:
        # Extract only math-related characters
        expression = "".join(re.findall(r'[0-9\+\-\*\/\(\)\.]', query))
        result = eval(expression)
        return f"Calculation Result: {result}"
    except:
        return "Calculation Error: Please provide a valid math expression."

def tool_weather(query):
    try:
        # Simple extraction: assume the last word or capitalized word is the city
        city_match = re.search(r'\b[A-Z][a-z]+\b', query)
        city = city_match.group() if city_match else query.split()[-1]
        
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            return f"Weather in {city}: {data['main']['temp']}°C, {data['weather'][0]['description']}."
        return f"Weather Error: Could not find data for '{city}'."
    except Exception as e:
        return f"Weather Tool Error: {e}"

def tool_summarizer(query):
    # Mock summarization logic for Assignment 3
    return f"Summary: You are inquiring about '{query[:30]}...' (Processed by Summarizer Tool)"

tools = {
    "calculator": tool_calculator,
    "weather": tool_weather,
    "summarizer": tool_summarizer
}

# 4. LLM Router Logic
def select_tool(query):
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": """
                You are a tool selection AI. Your job is to classify the user's intent.
                
                Available tools:
                1. calculator -> for math, numbers, averages, or equations.
                2. weather -> for temperature, climate, or city forecasts.
                3. summarizer -> for general text, summaries, or explaining concepts.

                Reply with ONLY one word from the list above.
                """
            },
            {"role": "user", "content": query}
        ]
    )

    tool = response.choices[0].message.content.strip().lower()
    # Filter out any non-tool words (handling chatty LLM responses)
    for t in tools:
        if t in tool:
            return t
    return "summarizer" # Default fallback

# 5. Agent Orchestration
def agent(query):
    logging.info(f"User Input: {query}")

    selected_tool = select_tool(query)
    logging.info(f"Selected Tool: {selected_tool}")

    output = tools[selected_tool](query)
    logging.info(f"Final Output: {output}")

    return selected_tool, output

# 6. Main Interaction Loop
if __name__ == "__main__":
    print("---- Assignment 3: Tool Routing Agent ----")
    while True:
        user_query = input("\nYou: ").strip()
        if user_query.lower() in ["exit", "quit"]:
            break
        
        tool_used, response = agent(user_query)
        print(f"Agent [Used {tool_used}]: {response}")