Weather AI Analytics Agent
A minimal full-stack application that uses a LangChain agent to provide real-time weather information for any city.
---
🚀 Features
AI Agent: Uses LangChain and OpenRouter (GPT-3.5 Turbo) to understand user intent.

Weather Tool: A dedicated tool that the agent invokes specifically for weather-related queries.

FastAPI Backend: A robust Python API to handle requests and manage the agent logic.

React Frontend: A clean interface where users can chat with the AI.

---
🛠️ Project Structure
Plaintext

WEATHER-LLM-APP/
├── backend/
│   ├── main.py          # FastAPI app
│   ├── agent.py         # LangChain Agent logic
│   ├── weather_tool.py  # Weather data tool
│   └── .env             # API Keys (Local only)
└── frontend/
    └── src/             # React source code
    ---


---
⚙️ Setup Instructions
1. Backend Setup
Navigate to the backend folder:

Bash

cd backend
Create a virtual environment and activate it:

Bash

python -m venv .venv
.\.venv\Scripts\activate
Install dependencies:

Bash

pip install -r requirements.txt
Configure environment variables:

Create a .env file based on .env.example.

Add your OPENROUTER_API_KEY.

Start the server:

Bash

uvicorn main:app --reload
---
2. Frontend Setup
Navigate to the frontend folder:

Bash

cd frontend
Install dependencies:

Bash

npm install
Run the application:

Bash

npm run dev
---
📝 How it Works
The user enters a query like "What is the weather in Pune?".

The React frontend sends this to the FastAPI /chat endpoint.

The LangChain agent analyzes the text and decides to use the WeatherTool.

The tool returns the weather data, and the agent formats a natural response for the user.