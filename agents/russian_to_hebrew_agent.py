"""
Russian to Hebrew Translator Agent
Second agent in the translation chain
"""
import os
from .base_agent import BaseAgent
from openai import OpenAI


class RussianToHebrewAgent(BaseAgent):
    """
    Translator agent that converts Russian text to Hebrew.
    Uses OpenAI GPT model for translation.
    """

    def __init__(self, api_key: str = None):
        """
        Initialize the Russian to Hebrew translator agent.

        Args:
            api_key: OpenAI API key (optional, can use environment variable)
        """
        super().__init__(
            name="RussianToHebrew",
            source_language="Russian",
            target_language="Hebrew"
        )

        # Initialize OpenAI client
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key must be provided or set in OPENAI_API_KEY environment variable")

        self.client = OpenAI(api_key=self.api_key)
        self.model = "gpt-4o-mini"

    def translate(self, text: str) -> str:
        """
        Translate Russian text to Hebrew.

        Args:
            text: Russian text to translate

        Returns:
            Hebrew translation

        Raises:
            Exception: If translation fails
        """
        try:
            system_prompt = """You are a professional translator specializing in Russian to Hebrew translation.
Your task is to translate the given Russian text to Hebrew accurately and naturally.
Preserve the meaning, tone, and style of the original text.
Return ONLY the Hebrew translation without any explanations or additional text."""

            user_prompt = f"Translate the following Russian text to Hebrew:\n\n{text}"

            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.3,
                max_tokens=1000
            )

            translated_text = response.choices[0].message.content.strip()

            if not translated_text:
                raise ValueError("Translation resulted in empty text")

            return translated_text

        except Exception as e:
            self.logger.error(f"Translation error: {str(e)}")
            raise Exception(f"Failed to translate Russian to Hebrew: {str(e)}")
