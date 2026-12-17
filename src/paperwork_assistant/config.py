from pydantic import SecretStr, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")
    anthropic_api_key: SecretStr
    llm_model: str = Field(default='claude-sonnet-5-5')

if __name__ == "__main__":
    print(Settings())

