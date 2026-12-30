from app.config import settings

s = settings()

print("Gemini Chat Model:", s.gemini_chat_model)
print("Gemini Embedding Model:", s.gemini_embed_model)
print("Embedding Dimension:", s.embed_dim)