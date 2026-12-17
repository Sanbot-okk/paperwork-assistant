import anthropic
from paperwork_assistant.config import Settings

settings = Settings()
client = anthropic.Anthropic(api_key=settings.anthropic_api_key.get_secret_value())

response = client.messages.create(
    model = settings.llm_model,
    max_tokens = 600,
    system="You answer questions about French administration. "
           "Reply in at most 2 sentences of plain text, with no lists or headings.",
    messages = [{"role": "user", "content": "What is carte vitale?"}]
)

print(response.content[0].text)
print(response.usage.input_tokens, response.usage.output_tokens, response.stop_reason)