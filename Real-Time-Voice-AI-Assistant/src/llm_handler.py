
import requests

def generate_response(messages):
    if not messages:
        return "Please enter a message."

    url = "http" + "://localhost:11434/api/chat"

    payload = {
        "model": "llama3.2:1b",
        "messages": messages,
        "stream": False,
        "options": {
            "temperature": 0.3,
            "num_predict": 150
        }
    }

    try:
        response = requests.post(url, json=payload, timeout=60)
        response.raise_for_status()
        result = response.json()
        answer = result.get("message", {}).get("content", "")

        if not answer:
            return "The AI model returned an empty response."

        return answer.strip()

    except requests.exceptions.Timeout:
        return "The AI model took too long to respond."

    except requests.exceptions.ConnectionError:
        return "Could not connect to Ollama. Please check whether Ollama is running."

    except requests.exceptions.RequestException as error:
        return f"LLM request failed: {error}"

    except ValueError:
        return "Could not read the AI model response."

