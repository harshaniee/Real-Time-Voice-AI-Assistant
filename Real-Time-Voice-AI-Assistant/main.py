from src.llm_handler import generate_response
from src.conversation_manager import ConversationManager
from src.text_to_speech import speak_text


def main():
    print("=== Real-Time Voice AI Assistant ===")

    conversation = ConversationManager()

    while True:
        user_text = input("\nYou (type 'exit' to quit, 'clear' to reset): ")

        if user_text.lower() == "exit":
            print("Conversation ended.")
            break

        if user_text.lower() == "clear":
            conversation.clear_history()
            print("Conversation cleared.")
            continue

        if not user_text.strip():
            print("Please enter a message.")
            continue

        conversation.add_user_message(user_text)

        response = generate_response(conversation.get_history())

        print("\nAI Assistant:", response)

        conversation.add_assistant_message(response)

        speak_text(response)


if __name__ == "__main__":
    main()
    