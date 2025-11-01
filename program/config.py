"""
Configuration module for the Translation Chain Orchestration System
Manages API keys and other configuration settings
"""
import os
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """Configuration class for managing API keys and settings."""

    def __init__(self):
        """Initialize configuration from environment variables."""
        self.openai_api_key: Optional[str] = os.getenv("OPENAI_API_KEY")

    def validate(self) -> bool:
        """
        Validate that all required configuration is present.

        Returns:
            True if configuration is valid, False otherwise
        """
        if not self.openai_api_key:
            return False
        return True

    def get_api_key(self) -> str:
        """
        Get the OpenAI API key.

        Returns:
            API key string

        Raises:
            ValueError: If API key is not configured
        """
        if not self.openai_api_key:
            raise ValueError(
                "OpenAI API key not found. "
                "Please set the OPENAI_API_KEY environment variable."
            )
        return self.openai_api_key


# Global configuration instance
config = Config()
