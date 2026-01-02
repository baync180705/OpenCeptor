import os
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()

MODE = os.getenv("MODE")

def debug_mode() -> bool:
    if MODE == 'debug':
        return True
    else:
        return False

class Settings(BaseSettings):
    APP_NAME: str = "OpenCeptor"
    PORT: int = os.getenv("PORT")
    DEBUG_MODE: bool = debug_mode()

settings = Settings()