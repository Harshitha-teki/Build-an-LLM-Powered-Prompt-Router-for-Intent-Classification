# LLM-Powered Prompt Router for Intent Classification

## Project Overview
This project is a production-ready intent-based routing system. It uses a two-step "Classify then Respond" architecture to ensure users get specialized, high-quality responses from expert AI personas rather than a single generic prompt.

## Core Features
- **Intent Classification**: Uses `gpt-4o-mini` to detect user intent (Code, Data, Writing, Career, or Unclear).
- **Specialized Expert Personas**: Includes 4 distinct system prompts (Code Expert, Data Analyst, Writing Coach, Career Advisor) stored in `app/prompts.py`.
- **Structured JSON Output**: The classifier is engineered to return valid JSON with intent and confidence scores.
- **Robust Error Handling**: If the LLM returns an error (like a 429 Quota limit) or malformed JSON, the system gracefully defaults to an "unclear" intent.
- **Observation Logging**: All requests, intents, and responses are logged to `route_log.jsonl`.

## Project Structure
```text
LLM Router/
├── app/
│   ├── classifier.py   # Step 1: Intent Detection
│   ├── router.py       # Step 2: Expert Persona Routing
│   ├── prompts.py      # Configuration for System Prompts
│   ├── logger.py       # JSONL Logging logic
│   └── main.py         # Application Entry Point
├── Dockerfile          # Container configuration
├── docker-compose.yml  # Multi-container orchestration
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variable template
└── route_log.jsonl     # Generated activity logs

## Setup and Installation 
1. Prerequisites

Docker and Docker Compose installed.
An OpenAI API Key.

2. Running the Application
Clone the repository and navigate to the project root.

Create a .env file and add your key:

OPENAI_API_KEY=your_sk_key_here

3. Build and start the container:

Bash
docker-compose up --build

4.In a separate terminal, enter the interactive session to talk to the AI:

Bash
docker exec -it prompt-router python app/main.py

## Testing & Validation
The system was tested using 15 mandatory test cases covering all intents.

Note on API Quota: During final testing, the API key reached its usage limit (Error 429). The system's error-handling logic successfully caught this exception, preventing a crash and defaulting to the "unclear" intent as per the project requirements.