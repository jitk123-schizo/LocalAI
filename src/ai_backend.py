"""
AI Backend using Ollama for local inference.
"""

import ollama
from typing import Generator, List, Dict
from .config import OLLAMA_MODEL, OLLAMA_HOST, OLLAMA_SYSTEM_PROMPT, MAX_HISTORY_MESSAGES


class AIBackend:
    """Handles communication with Ollama AI model."""

    def __init__(self):
        self.client = ollama.Client(host=OLLAMA_HOST)
        self.conversation_history: List[Dict[str, str]] = []
        self.system_prompt = OLLAMA_SYSTEM_PROMPT

    def generate_response(self, user_message: str) -> Generator[str, None, None]:
        """
        Generate a streaming response from the AI model.

        Args:
            user_message: The user's input message

        Yields:
            Chunks of the AI's response as they're generated
        """
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })

        # Prepare messages for the model (system + history)
        messages = [{"role": "system", "content": self.system_prompt}]
        messages.extend(self.conversation_history[-MAX_HISTORY_MESSAGES:])

        # Stream the response
        full_response = ""
        try:
            stream = self.client.chat(
                model=OLLAMA_MODEL,
                messages=messages,
                stream=True
            )

            for chunk in stream:
                if 'message' in chunk and 'content' in chunk['message']:
                    content = chunk['message']['content']
                    full_response += content
                    yield content

        except Exception as e:
            error_msg = f"Error communicating with AI: {str(e)}"
            yield error_msg
            full_response = error_msg

        # Add assistant response to history
        self.conversation_history.append({
            "role": "assistant",
            "content": full_response
        })

    def clear_history(self):
        """Clear the conversation history."""
        self.conversation_history = []

    def get_history_length(self) -> int:
        """Get the number of messages in history."""
        return len(self.conversation_history)
