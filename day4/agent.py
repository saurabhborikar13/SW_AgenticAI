import os
import json
import re
import random
import requests
from openai import OpenAI

# --- 1. API CONFIGURATION ---
GROQ_API_KEY = ""
WEATHER_API_KEY = "" 

MODEL_NAME = "openai/gpt-oss-120b" 

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

# --- 2. DYNAMIC TOOLS ---

def tool_calculator(expression):
    try:
        clean_expr = "".join(re.findall(r'[0-9\+\-\*\/\(\)\.]', str(expression)))
        return str(eval(clean_expr))
    except Exception as e:
        return f"Math Error: {e}"

def tool_weather(location):
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={location}&appid={WEATHER_API_KEY}&units=metric"
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            temp = data['main']['temp']
            desc = data['weather'][0]['description']
            return f"{temp}°C, {desc}"
        return f"Error: Location not found."
    except Exception as e:
        return f"Weather API Error: {e}"

def tool_summarizer(data):
    return f"Final Summary: The operation concluded with: {data}."

def tool_randomizer(dummy):
    return str(random.randint(1, 100))

TOOL_REGISTRY = {
    "calculator": tool_calculator,
    "weather": tool_weather,
    "summarizer": tool_summarizer,
    "randomizer": tool_randomizer
}

# --- 3. THE PLANNING AGENT ---

class FinalPlanningAgent:
    def get_plan(self, query):
        tools_list = ", ".join(TOOL_REGISTRY.keys())
        system_prompt = f"""
        Available Tools: {tools_list}
        Return a JSON list of steps. Use 'PREVIOUS_RESULT' for sequential data.
        Example: [{{"step": 1, "tool": "randomizer", "input": ""}}, {{"step": 2, "tool": "calculator", "input": "PREVIOUS_RESULT + 10"}}]
        Query: {query}
        """

        try:
            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=[{"role": "system", "content": system_prompt}, {"role": "user", "content": query}],
                temperature=0 
            )
            raw_text = response.choices[0].message.content.strip()
            json_text = re.search(r'\[.*\]', raw_text, re.DOTALL).group()
            return json.loads(json_text)
        except:
            return []

    def execute(self, query):
        plan = self.get_plan(query)
        if not plan: return "Failed to generate plan."

        print(f"\n[Generated Plan]: " + " -> ".join([s['tool'] for s in plan]))
        
        current_data = ""
        # --- THE EXECUTION LOOP ---
        for step in plan:
            name = step['tool']
            inp = str(step['input'])
            
            if "PREVIOUS_RESULT" in inp:
                inp = inp.replace("PREVIOUS_RESULT", str(current_data))
            elif not inp or inp == "" or inp == "None":
                inp = current_data

            if name in TOOL_REGISTRY:
                print(f"--- Step {step['step']}: {name} ---")
                print(f"Input: {inp}") # Show intermediate input
                
                # Call the tool and store result
                current_data = TOOL_REGISTRY[name](inp)
                
                # --- THIS IS THE INTERMEDIATE OUTPUT ---
                print(f"Output: {current_data}") 
            
        return current_data

# --- 4. EXECUTION ---
if __name__ == "__main__":
    agent = FinalPlanningAgent()
    print("--- Multi-Step Agent with Intermediate Outputs ---")
    while True:
        user_in = input("\nYou: ").strip()
        if user_in.lower() in ['exit', 'quit']: break
        if user_in:
            final_res = agent.execute(user_in)
            print(f"\nFinal Agent Response: {final_res}")