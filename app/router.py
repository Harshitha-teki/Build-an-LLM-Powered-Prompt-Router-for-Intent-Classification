import os
from google import genai
import app.prompts as prompts

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def route_and_respond(message, intent_data):
    intent = intent_data.get('intent', 'unclear')
    system_prompt = prompts.SYSTEM_PROMPTS.get(intent, "Assistant")
    
    if intent == 'unclear':
        return "I'm not sure what you need. Are you asking about coding, data, writing, or career?"

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"Role: {system_prompt}\n\nUser Question: {message}"
        )
        return response.text
    except Exception as e:
        return f"Routing Error: {e}"