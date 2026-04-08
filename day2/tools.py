import datetime
import requests

def calculator(expression):
    """Tool 1: Performs basic math."""
    try:
        return eval(expression)
    except:
        return "Error: Invalid math expression."



# Replace with your actual API key from OpenWeatherMap
API_KEY = "" 

def get_weather(city):
    """Tool 2: Real-time Weather API."""
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        if response.status_code == 200:
            temp = data['main']['temp']
            desc = data['weather'][0]['description']
            return f"The weather in {city} is {temp}°C with {desc}."
        else:
            return f"Error: Could not find city '{city}'."
    except Exception as e:
        return f"Error: Connection failed. {e}"



def text_summarizer(text):
    """Tool 3: A simple text summarizer."""
    # Simple logic: returns the first 10 words + "..."
    words = text.split()
    if len(words) > 10:
        return " ".join(words[:10]) + "..."
    return text