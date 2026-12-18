import anthropic
from paperwork_assistant.config import Settings
from collections.abc import Iterator
import time
import logging
logger = logging.getLogger(__name__)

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

    def stream(self, question:str) -> Iterator[str]:
        start_time = time.perf_counter()
        first_token_time = None
        with self._client.messages.stream(
            model=self._settings.llm_model,
            max_tokens=300,
            system="You answer questions about French administration. "
                            "Reply in at most 2 sentences of plain text, with no lists or headings.",
            messages = [{"role": "user", "content": question}]
        ) as response:
            for text in response.text_stream:
                if first_token_time is None:
                    first_token_time = time.perf_counter()
                yield text
            end_time = time.perf_counter()
            time_to_first_token = first_token_time-start_time
            tot_time = end_time-start_time
            logger.info("Time to first token: %.2f", time_to_first_token)
            logger.info("Total time: %.2f", tot_time)
