from pathlib import Path
from dotenv import load_dotenv
import os

dotenv_path = Path(__file__).resolve().parent / ".env"
print("Loading .env from:", dotenv_path)  # 👈 Add this line
load_dotenv(dotenv_path=dotenv_path)

print("PG_HOST:", os.getenv("PG_HOST"))
print("PG_PORT:", os.getenv("PG_PORT"))
print("PG_USER:", os.getenv("PG_USER"))
print("PG_PASSWORD:", os.getenv("PG_PASSWORD"))
print("PG_DB:", os.getenv("PG_DB"))