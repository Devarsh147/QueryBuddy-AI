from dotenv import load_dotenv
import os

load_dotenv()

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"

DB_CONFIG = {
    "host": "localhost",
    "port": 3306,
    "user": "querybuddy_user",
    "password": os.environ.get("QUERYBUDDY_DB_PASSWORD"),
    "database": "QUERY_BUDDY_BD"
}

DATABASES = {
    "default": DB_CONFIG
}