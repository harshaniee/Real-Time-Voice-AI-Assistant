# Real-Time Voice AI Assistant

## 1. Project Overview

This is a Python-based Real-Time Voice AI Assistant that captures voice input, converts speech into text, sends the text to a Large Language Model (LLM), and generates an AI response.

## 2. Technologies Used

- Python
- FastAPI
- Uvicorn
- Pydantic
- OpenAI Whisper (Speech-to-Text)
- Ollama
- Llama 3.2 1B
- Requests
- Text-to-Speech

## 3. Project Structure

| File | Description |
|---|---|
| `src/audio_recorder.py` | Records audio |
| `src/speech_to_text.py` | Converts audio into text |
| `src/llm_handler.py` | Communicates with the local LLM |
| `src/conversation_manager.py` | Manages conversation history |
| `src/text_to_speech.py` | Converts text into speech |
| `src/audio_player.py` | Plays generated audio |
| `main.py` | Main application |
| `api.py` | FastAPI backend |
| `tests/test_api.py` | API automated tests |

## 4. Requirements

- Python 3.10 or later
- Ollama installed
- Llama 3.2 1B model
- Dependencies listed in `requirements.txt`

## 5. Setup Instructions

### Step 1: Create a virtual environment

```powershell
python -m venv .venv
```

### Step 2: Activate the virtual environment

```powershell
.venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### Step 4: Download the LLM model

```powershell
ollama pull llama3.2:1b
```

### Step 5: Start Ollama

Make sure Ollama is running locally.

## 6. LLM Integration

The project uses Ollama's local API:

`http://localhost:11434/api/chat`

The `generate_response()` function in `src/llm_handler.py` sends conversation history to the local LLM and returns its response.

## 7. FastAPI Backend

The backend provides HTTP endpoints for interacting with the AI assistant.

### Start the API Server

```powershell
uvicorn api:app --reload
```

The API runs at:

`http://127.0.0.1:8000`

### API Documentation

Open the following URL in a browser:

`http://127.0.0.1:8000/docs`

FastAPI provides interactive Swagger documentation for testing the endpoints.

### Available API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Checks whether the API is running |
| GET | `/health` | Health check |
| GET | `/test` | Basic API test |
| POST | `/chat` | Sends a message and receives an AI response |
| DELETE | `/reset/{session_id}` | Clears a conversation session |

### Chat Request Example

```json
{
  "session_id": "test123",
  "message": "Hello, introduce yourself."
}
```

### Chat Response Example

```json
{
  "session_id": "test123",
  "user_message": "Hello, introduce yourself.",
  "ai_response": "Hello! I am your AI assistant."
}
```

## 8. Session Management

Each session maintains its own conversation history. Sending multiple messages with the same session ID allows the assistant to use previous conversation context.

The reset endpoint clears the conversation history for a session.

**Note:** Session data is currently stored in memory and is cleared when the API server restarts.

## 9. Input Validation and Error Handling

- Empty or invalid inputs are rejected.
- Session IDs and messages have length limits.
- Unknown sessions return a 404 error during reset.
- AI service failures return a structured error response.

## 10. Testing

The API was tested using Swagger UI and automated tests.

### Test Cases

| Test Case | Expected Result |
|---|---|
| Health check | API returns healthy status |
| Successful chat request | AI response is returned |
| Conversation context | Previous messages are maintained |
| Empty message validation | Invalid input is rejected |
| Successful session reset | Conversation history is cleared |
| Reset unknown session | 404 error is returned |

### Automated Test Command

```powershell
python -m pytest tests/test_api.py -v
```

### Test Results

**6 automated tests passed successfully.**

## 11. Configuration and Security

- The local Ollama model does not require a cloud API key by default.
- Never commit API keys or `.env` files.
- Do not expose the local Ollama API publicly.

## 12. Current Progress

- Speech-to-text module implemented and tested.
- Local LLM integration implemented and tested.
- Conversation history management implemented.
- FastAPI backend endpoints implemented.
- Input validation and error handling implemented.
- Automated API tests completed successfully.