import os

from dotenv import load_dotenv

load_dotenv()

# =========================================
# OLLAMA
# =========================================

OLLAMA_URL = os.getenv("OLLAMA_URL")

MODEL_NAME = os.getenv("MODEL_NAME")

# =========================================
# API
# =========================================

API_URL = os.getenv("API_URL")

# =========================================
# CHROMADB
# =========================================

CHROMA_DB_PATH = os.getenv("CHROMA_DB_PATH")

CHROMA_COLLECTION = os.getenv("CHROMA_COLLECTION")

# =========================================
# REPOSITORIES
# =========================================

REPOSITORIES = [

    {
        "url": os.getenv("REPO_1_URL"),
        "branch": os.getenv("REPO_1_BRANCH")
    },

    {
        "url": os.getenv("REPO_2_URL"),
        "branch": os.getenv("REPO_2_BRANCH")
    }
]

# =========================================
# OUTPUT
# =========================================

OUTPUT_JSON = os.getenv("OUTPUT_JSON")

# =========================================
# CACHE
# =========================================

HASH_CACHE = os.getenv("HASH_CACHE")