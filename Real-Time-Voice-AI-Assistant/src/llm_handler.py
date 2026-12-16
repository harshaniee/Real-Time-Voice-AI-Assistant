def generate_response(user_text):
    if not user_text:
        return "I didn't hear anything. Please try again."
    response = f"You said: {user_text}"
    return response
if __name__ == "__main__":
    text = "Hello, how are you?"
    answer = generate_response(text)
    print("AI Response:", answer)