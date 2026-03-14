import os
import json
from google import genai
from dotenv import load_dotenv
import app.prompts as prompts

load_dotenv()
# The client automatically handles the API key from environment
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def classify_intent(message):
    try:
        # gemini-2.5-flash is the stable 2026 model
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"{prompts.CLASSIFIER_PROMPT}\n\nUser message: {message}",
            config={'response_mime_type': 'application/json'}
        )
        return json.loads(response.text)
    except Exception as e:
        print(f"Classifier Error: {e}")
        return {"intent": "unclear", "confidence": 0.0}