import anthropic
from paperwork_assistant.config import Settings

class ClaudeClient:
    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        self._client = anthropic.Anthropic(api_key=settings.anthropic_api_key.get_secret_value())


    def ask(self, question:str) -> str:
        response = self._client.messages.create(
            model = self._settings.llm_model,
            max_tokens = 600,
            system="You answer questions about French administration. "
                "Reply in at most 2 sentences of plain text, with no lists or headings.",
            messages = [{"role": "user", "content": question}]
        )
        texts = [b.text for b in response.content if b.type == "text"]
        return ("".join(texts))