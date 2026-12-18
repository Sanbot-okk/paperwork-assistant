import anthropic
from paperwork_assistant.config import Settings
import time

settings = Settings()
client = anthropic.Anthropic(api_key=settings.anthropic_api_key.get_secret_value())


start_time = time.perf_counter()
first_token_time = None
with client.messages.stream(
    model=settings.llm_model,
    max_tokens=300,
    messages=[{"role": "user", "content": "Explain a carte vitale in 10 sentences"}]
) as stream:
    for text in stream.text_stream:
        if first_token_time is None:
            first_token_time = time.perf_counter()
        print(text, end="", flush=True)
print()
end_time = time.perf_counter()
print(f"TTFT: {first_token_time-start_time:.2f}s")
print(f"Total time: {end_time-start_time:.2f}s")