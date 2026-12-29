"""Loads test settings from environment variables or the .env file."""
import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    """Central place for all run settings."""

    URL = os.getenv("ZEN_URL", "https://www.zenclass.in/login")
    USERNAME = os.getenv("ZEN_USERNAME", "")
    PASSWORD = os.getenv("ZEN_PASSWORD", "")
    HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
    TIMEOUT = 20

    # Deliberately fake account, so failed attempts never lock your real one
    INVALID_USERNAME = "invalid.user@example.com"
    INVALID_PASSWORD = "WrongPassword@123"
