import os
import json 
from dataclasses import dataclass
from dotenv import load_dotenv 

load_dotenv()

@dataclass(frozen=True)
class Settings:
    database_url: str
    cors_origins: list[str]

def get_settings() -> Settings:
    return Settings(
    database_url=os.getenv("DATABASE_URL"),
    cors_origins=json.loads(os.getenv("CORS_ORIGINS", '["http://localhost:3000"]'))
    )