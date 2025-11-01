"""
Base Agent Class for Translation Agents
Provides common interface and functionality for all translation agents
"""
from abc import ABC, abstractmethod
from typing import Dict, Any
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class BaseAgent(ABC):
    """
    Abstract base class for all translation agents.
    Defines the interface and common functionality.
    """

    def __init__(self, name: str, source_language: str, target_language: str):
        """
        Initialize the base agent.

        Args:
            name: Name of the agent
            source_language: Source language for translation
            target_language: Target language for translation
        """
        self.name = name
        self.source_language = source_language
        self.target_language = target_language
        self.logger = logging.getLogger(f"{__name__}.{name}")

    @abstractmethod
    def translate(self, text: str) -> str:
        """
        Abstract method for translation.
        Must be implemented by all agent subclasses.

        Args:
            text: Text to translate

        Returns:
            Translated text

        Raises:
            Exception: If translation fails
        """
        pass

    def process(self, text: str) -> Dict[str, Any]:
        """
        Process translation request with metadata and error handling.

        Args:
            text: Text to translate

        Returns:
            Dictionary containing translation result and metadata
        """
        start_time = datetime.now()

        try:
            self.logger.info(f"Starting translation from {self.source_language} to {self.target_language}")
            self.logger.debug(f"Input text: {text}")

            # Validate input
            if not text or not isinstance(text, str):
                raise ValueError("Input text must be a non-empty string")

            # Perform translation
            translated_text = self.translate(text)

            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds()

            result = {
                "success": True,
                "agent_name": self.name,
                "source_language": self.source_language,
                "target_language": self.target_language,
                "input_text": text,
                "translated_text": translated_text,
                "timestamp": start_time.isoformat(),
                "duration_seconds": duration,
                "error": None
            }

            self.logger.info(f"Translation completed successfully in {duration:.2f} seconds")
            self.logger.debug(f"Output text: {translated_text}")

            return result

        except Exception as e:
            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds()

            self.logger.error(f"Translation failed: {str(e)}")

            result = {
                "success": False,
                "agent_name": self.name,
                "source_language": self.source_language,
                "target_language": self.target_language,
                "input_text": text,
                "translated_text": None,
                "timestamp": start_time.isoformat(),
                "duration_seconds": duration,
                "error": str(e)
            }

            return result

    def __str__(self) -> str:
        """String representation of the agent."""
        return f"{self.name} ({self.source_language} → {self.target_language})"

    def __repr__(self) -> str:
        """Detailed representation of the agent."""
        return f"<{self.__class__.__name__} name='{self.name}' {self.source_language}→{self.target_language}>"
