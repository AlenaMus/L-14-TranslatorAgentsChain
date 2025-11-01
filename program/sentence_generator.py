"""
Sentence Generator Module
Generates random English sentences for testing the translation chain
"""
import random
from typing import List


class SentenceGenerator:
    """Generates random English sentences of varying complexity."""

    def __init__(self):
        """Initialize the sentence generator with word banks."""
        self.subjects = [
            "The cat", "A dog", "The student", "My friend", "The teacher",
            "The engineer", "A scientist", "The artist", "The manager", "The doctor",
            "Her sister", "His brother", "The child", "A customer", "The driver",
            "The pilot", "A musician", "The chef", "The athlete", "The writer"
        ]

        self.verbs = [
            "walks", "runs", "studies", "works", "creates", "develops",
            "teaches", "learns", "writes", "reads", "thinks", "speaks",
            "listens", "watches", "builds", "designs", "plays", "cooks",
            "drives", "flies", "sings", "dances", "paints", "explores"
        ]

        self.objects = [
            "in the park", "at the office", "in the library", "at home",
            "in the classroom", "at the museum", "in the garden", "at the beach",
            "in the city", "at the restaurant", "in the mountains", "by the lake",
            "at the concert", "in the studio", "at the hospital", "in the laboratory",
            "at the airport", "in the kitchen", "on the street", "at the store"
        ]

        self.time_phrases = [
            "every morning", "each afternoon", "every evening", "on weekends",
            "during the week", "in summer", "during winter", "in spring",
            "throughout autumn", "all year round", "on Mondays", "every day",
            "twice a week", "once a month", "regularly", "occasionally",
            "frequently", "sometimes", "often", "always"
        ]

        self.descriptors = [
            "carefully", "quickly", "slowly", "patiently", "enthusiastically",
            "diligently", "professionally", "creatively", "efficiently", "thoroughly",
            "happily", "peacefully", "eagerly", "confidently", "skillfully",
            "gracefully", "boldly", "gently", "passionately", "meticulously"
        ]

        self.additional_clauses = [
            "because it brings joy", "to improve their skills", "with great dedication",
            "to achieve their goals", "for personal growth", "with a positive attitude",
            "despite the challenges", "with unwavering commitment", "for the community",
            "to make a difference", "with enthusiasm and energy", "for better understanding",
            "with careful attention", "to expand their knowledge", "for professional development",
            "with determination", "to help others", "for creative expression",
            "with focus and precision", "to build something meaningful"
        ]

    def generate_sentence(self, min_words: int = 10, max_words: int = 20) -> str:
        """
        Generate a random English sentence.

        Args:
            min_words: Minimum number of words (default: 10)
            max_words: Maximum number of words (default: 20)

        Returns:
            A randomly generated sentence
        """
        # Start with basic structure
        subject = random.choice(self.subjects)
        verb = random.choice(self.verbs)
        obj = random.choice(self.objects)

        sentence = f"{subject} {verb} {obj}"

        # Add descriptor if needed
        if random.random() > 0.5:
            descriptor = random.choice(self.descriptors)
            sentence = f"{subject} {verb} {descriptor} {obj}"

        # Add time phrase if needed
        if random.random() > 0.3:
            time_phrase = random.choice(self.time_phrases)
            sentence = f"{sentence} {time_phrase}"

        # Add additional clause if word count is still low
        word_count = len(sentence.split())
        if word_count < min_words or (word_count < max_words and random.random() > 0.4):
            clause = random.choice(self.additional_clauses)
            sentence = f"{sentence} {clause}"

        # Ensure sentence ends with period
        sentence = sentence.strip() + "."

        return sentence

    def generate_sentences(self, count: int, min_words: int = 10, max_words: int = 20) -> List[str]:
        """
        Generate multiple random sentences.

        Args:
            count: Number of sentences to generate
            min_words: Minimum words per sentence
            max_words: Maximum words per sentence

        Returns:
            List of generated sentences
        """
        sentences = []
        for _ in range(count):
            sentence = self.generate_sentence(min_words, max_words)
            sentences.append(sentence)

        return sentences
