import os
from dotenv import load_dotenv

load_dotenv()

# LLM Provider 
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "groq")       

# Models
LLM_MODEL    = os.getenv("LLM_MODEL",   "llama-3.3-70b-versatile")
EMBED_MODEL  = os.getenv("EMBED_MODEL", "sentence-transformers/all-MiniLM-L6-v2")

# API Keys
GROQ_API_KEY   = os.getenv("GROQ_API_KEY",   "")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

# Ollama
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

# Vector Store
VECTOR_DB_TYPE      = os.getenv("VECTOR_DB_TYPE",      "pgvector")
PGVECTOR_CONNECTION = os.getenv("PGVECTOR_CONNECTION", "")
PGVECTOR_COLLECTION = os.getenv("PGVECTOR_COLLECTION", "documents")

# Zoho (India region) 
ZOHO_CLIENT_ID     = os.getenv("ZOHO_CLIENT_ID",     "")
ZOHO_CLIENT_SECRET = os.getenv("ZOHO_CLIENT_SECRET", "")
ZOHO_REFRESH_TOKEN = os.getenv("ZOHO_REFRESH_TOKEN", "")
ZOHO_ACCESS_TOKEN  = os.getenv("ZOHO_ACCESS_TOKEN",  "")
ZOHO_REDIRECT_URI  = os.getenv("ZOHO_REDIRECT_URI",  "https://www.zoho.com/people")
ZOHO_TOKEN_URL     = os.getenv("ZOHO_TOKEN_URL",     "https://accounts.zoho.in/oauth/v2/token")
ZOHO_BASE_URL      = os.getenv("ZOHO_BASE_URL",      "https://people.zoho.in")
ALLOWED_DOMAIN     = os.getenv("ALLOWED_DOMAIN",     "prodevans.com")
 
# MCP Server 
MCP_SERVER_HOST = os.getenv("MCP_SERVER_HOST")
MCP_SERVER_PORT = int(os.getenv("MCP_SERVER_PORT"))
MCP_SERVER_URL = os.getenv("MCP_SERVER_URL", "http://localhost:8001/sse")
 
# FastAPI - Agentic Backend Server
APP_HOST    = os.getenv("APP_HOST",    "0.0.0.0")
APP_PORT    = int(os.getenv("APP_PORT", "8002"))
FASTAPI_URL = os.getenv("FASTAPI_URL", "http://localhost:8002")

OAUTH_BASE = os.getenv("OAUTH_BASE", "https://accounts.zoho.in")

PG_HOST = os.getenv("PG_HOST")
PG_PORT = os.getenv("PG_PORT")
PG_USER = os.getenv("PG_USER")
PG_PASSWORD = os.getenv("PG_PASSWORD")
PG_DB = os.getenv("PG_DB")

# Settings object 
class _Settings:
    zoho_base_url = ZOHO_BASE_URL
    oauth_base_url = OAUTH_BASE
    fastapi_url = FASTAPI_URL

 
settings = _Settings()