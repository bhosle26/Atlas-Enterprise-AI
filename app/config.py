
from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')

    # Gemini AI
    gemini_api_key: str = ''
    gemini_chat_model: str = 'gemini-3.5-flash-lite'
    gemini_embed_model: str = 'gemini-embedding-001'

    # PostgreSQL
    database_url: str = ''

    # Embeddings
    embed_dim: int = 1024

    # Document uploads
    max_upload_bytes: int = 10485760

    # Pinecone
    pinecone_api_key: str = ''
    pinecone_index_name: str = 'atlas-enterprise-ai-gemini'
    pinecone_cloud: str = 'aws'
    pinecone_region: str = 'us-east-1'
    pinecone_ready_timeout: int = 180

    # Application settings
    min_relevance: float = 0.25
    hitl_enabled: bool = True
    memory_turns: int = 6


@lru_cache
def settings() -> Settings:
    return Settings()
