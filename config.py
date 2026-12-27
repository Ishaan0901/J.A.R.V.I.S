from pathlib import Path

#   Groq Settings:
GROQ_MODEL = "openai/gpt-oss-20b"
GROQ_FALLBACK_MODELS = ["openai/gpt-oss-120b", "qwen/qwen3.8-27b"]
MAX_RETRIES = 3
REQUEST_TIMEOUT = 30

BASE_DIR = Path(__file__).parent
WORKSPACE_DIR = BASE_DIR / "workspace"
CODE_DIR = WORKSPACE_DIR/"generated_code"
DOCS_DIR = WORKSPACE_DIR/"documents"
OUTPUT_DIR = WORKSPACE_DIR/"outputs"

DB_PATH = BASE_DIR/"jarvis.db"

CODE_TIMEOUT = 10

APPROVED_FOLDERS= [DOCS_DIR, CODE_DIR, OUTPUT_DIR]