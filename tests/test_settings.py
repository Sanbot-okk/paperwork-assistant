from paperwork_assistant.config import Settings


def test_settings_read_env(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key")
    s = Settings()
    assert s.anthropic_api_key.get_secret_value() == "test-key"

def test_default_model(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key")
    s = Settings()
    assert s.llm_model == Settings.model_fields["llm_model"].default