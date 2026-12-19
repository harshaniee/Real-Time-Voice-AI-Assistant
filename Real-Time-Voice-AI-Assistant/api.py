
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from src.llm_handler import generate_response
from src.conversation_manager import ConversationManager
app = FastAPI(
    title="Real-Time Voice AI Assistant",
    description="Backend API for the voice assistant",
    version="1.0.0"
)
sessions = {}
class ChatRequest(BaseModel):
    session_id: str = Field(min_length=1, max_length=100)
    message: str = Field(min_length=1, max_length=1000)
class ChatResponse(BaseModel):
    session_id: str
    user_message: str
    ai_response: str
@app.get("/")
def home():
    return {"message": "Voice AI Assistant API is running!"}
@app.get("/health")
def health():
    return {"status": "healthy"}
@app.get("/test")
def test():
    return {"status": "success"}
@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        session_id = request.session_id.strip()
        message = request.message.strip()
        if not session_id or not message:
            raise HTTPException(
                status_code=400,
                detail={
                    "error": "Invalid input",
                    "message": "Session ID and message cannot be empty."
                }
            )
        if session_id not in sessions:
            sessions[session_id] = ConversationManager()
        conversation = sessions[session_id]
        conversation.add_user_message(message)
        response = generate_response(conversation.get_history())
        if not response or response.startswith(
            ("Could not connect", "The AI model took", "LLM request failed")
        ):
            conversation.messages.pop()
            raise HTTPException(
                status_code=503,
                detail={
                    "error": "AI service unavailable",
                    "message": response
                }
            )
        conversation.add_assistant_message(response)
        return {
            "session_id": session_id,
            "user_message": message,
            "ai_response": response
        }
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(
            status_code=500,
            detail={
                "error": "Internal server error",
                "message": "An unexpected error occurred."
            }
        )
@app.delete("/reset/{session_id}")
def reset_session(session_id: str):
    if session_id not in sessions:
        raise HTTPException(
            status_code=404,
            detail={
                "error": "Session not found",
                "message": "No conversation exists for this session."
            }
        )
    sessions[session_id].clear_history()
    return {
        "message": "Conversation reset successfully",
        "session_id": session_id
    }
