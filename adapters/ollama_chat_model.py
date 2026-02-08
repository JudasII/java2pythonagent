from typing import List, Optional
import ollama
from smolagents.models import Model, ChatMessage


class OllamaChatModel(Model):
    """
    Ollama adapter with chat-native integration for smolagents.

    - Uses ollama.chat (not generate)
    - Injects a persistent system prompt
    - Preserves full conversation state (system, user, assistant, tool)
    - No manual prompt reconstruction
    - LEVEL 1 observability (final raw snapshot)
    """

    def __init__(
        self,
        model_name: str,
        system_prompt: str,
        *,
        temperature: float = 0.2,
        show_raw: bool = True,
    ):
        self.model_name = model_name
        self.system_prompt = system_prompt
        self.temperature = temperature
        self.show_raw = show_raw

    def generate(
        self,
        messages: List[ChatMessage],
        stop_sequences: Optional[List[str]] = None,
        **kwargs
    ) -> ChatMessage:

        # 1. Build proper chat history for Ollama
        ollama_messages = []

        # Inject system prompt first
        ollama_messages.append({
            "role": "system",
            "content": self.system_prompt
        })

        # Forward full agent conversation state
        for m in messages:
            ollama_messages.append({
                "role": m.role,
                "content": self._content_to_text(m.content)
            })

        # 2. Call Ollama chat API
        response = ollama.chat(
            model=self.model_name,
            messages=ollama_messages,
            options={
                "temperature": self.temperature,
            }
        )

        # 3. Observability (raw snapshot)
        if self.show_raw:
            print("\n===== OLLAMA RAW RESPONSE =====")
            print(response)
            print("================================\n")

        # 4. Extract assistant content
        text = response["message"]["content"] or ""

        # 5. Optional stop sequence trimming
        if stop_sequences:
            for stop in stop_sequences:
                if stop in text:
                    text = text.split(stop)[0]

        # 6. Return clean assistant message
        return ChatMessage(
            role="assistant",
            content=text.strip()
        )

    def _content_to_text(self, content) -> str:
        if isinstance(content, str):
            return content

        if isinstance(content, list):
            parts = []
            for item in content:
                if isinstance(item, str):
                    parts.append(item)
                elif isinstance(item, dict) and "text" in item:
                    parts.append(item["text"])
            return "\n".join(parts)

        return str(content)
