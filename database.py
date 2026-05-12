from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from pathlib import Path

# --- NEW PATH LOGIC ---
# This finds the folder where database.py lives
BASE_DIR = Path(__file__).resolve().parent
# This points specifically to the .env file in that folder
env_path = BASE_DIR / ".env"

# Load the file using the specific path
load_dotenv(dotenv_path=env_path)
# ----------------------

DATABASE_URL = os.getenv("DATABASE_URL")

if DATABASE_URL is None:
    print("⚠️ WARNING: Still not finding .env!")
    DATABASE_URL = "postgresql://neondb_owner:npg_5HS6UhDaEnrX@ep-silent-credit-aqckhii6-pooler.c-8.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"
else:
    print("✅ SUCCESS: Loading configuration from .env file")

engine = create_engine(
    DATABASE_URL
)

SessionLocal = sessionmaker(bind=engine, autoflush=False)
Base = declarative_base()