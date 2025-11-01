"""
Error Analysis Module
Calculates variance and errors between input and output translations
"""
import numpy as np
from typing import List, Dict, Any
from difflib import SequenceMatcher
import re


class TranslationErrorAnalyzer:
    """Analyzes errors and variance between input and output translations."""

    def __init__(self):
        """Initialize the error analyzer."""
        pass

    @staticmethod
    def normalize_text(text: str) -> str:
        """
        Normalize text for comparison.

        Args:
            text: Text to normalize

        Returns:
            Normalized text
        """
        # Convert to lowercase
        text = text.lower()
        # Remove extra whitespace
        text = " ".join(text.split())
        # Remove punctuation at the end
        text = text.rstrip(".,!?;:")
        return text

    def calculate_similarity(self, text1: str, text2: str) -> float:
        """
        Calculate similarity ratio between two texts.
        Uses sequence matching algorithm.

        Args:
            text1: First text
            text2: Second text

        Returns:
            Similarity ratio (0.0 to 1.0, where 1.0 is identical)
        """
        norm1 = self.normalize_text(text1)
        norm2 = self.normalize_text(text2)

        return SequenceMatcher(None, norm1, norm2).ratio()

    def calculate_error_rate(self, original: str, final: str) -> float:
        """
        Calculate error rate as 1 - similarity.

        Args:
            original: Original text
            final: Final translated text

        Returns:
            Error rate (0.0 to 1.0, where 0.0 is no error)
        """
        similarity = self.calculate_similarity(original, final)
        return 1.0 - similarity

    def calculate_word_count_variance(self, original: str, final: str) -> float:
        """
        Calculate variance in word count.

        Args:
            original: Original text
            final: Final translated text

        Returns:
            Absolute difference in word count
        """
        original_words = len(original.split())
        final_words = len(final.split())
        return abs(original_words - final_words)

    def calculate_length_variance(self, original: str, final: str) -> float:
        """
        Calculate variance in character length.

        Args:
            original: Original text
            final: Final translated text

        Returns:
            Absolute difference in character length
        """
        return abs(len(original) - len(final))

    def calculate_levenshtein_distance(self, text1: str, text2: str) -> int:
        """
        Calculate Levenshtein distance (edit distance) between two texts.

        Args:
            text1: First text
            text2: Second text

        Returns:
            Minimum number of edits needed to transform text1 to text2
        """
        norm1 = self.normalize_text(text1)
        norm2 = self.normalize_text(text2)

        if len(norm1) < len(norm2):
            return self.calculate_levenshtein_distance(norm2, norm1)

        if len(norm2) == 0:
            return len(norm1)

        previous_row = range(len(norm2) + 1)
        for i, c1 in enumerate(norm1):
            current_row = [i + 1]
            for j, c2 in enumerate(norm2):
                insertions = previous_row[j + 1] + 1
                deletions = current_row[j] + 1
                substitutions = previous_row[j] + (c1 != c2)
                current_row.append(min(insertions, deletions, substitutions))
            previous_row = current_row

        return previous_row[-1]

    def calculate_normalized_edit_distance(self, original: str, final: str) -> float:
        """
        Calculate normalized edit distance (0 to 1).

        Args:
            original: Original text
            final: Final translated text

        Returns:
            Normalized edit distance (0.0 to 1.0)
        """
        distance = self.calculate_levenshtein_distance(original, final)
        max_length = max(len(self.normalize_text(original)), len(self.normalize_text(final)))

        if max_length == 0:
            return 0.0

        return distance / max_length

    def analyze_translation(self, original: str, final: str) -> Dict[str, Any]:
        """
        Perform comprehensive analysis of a translation.

        Args:
            original: Original English text
            final: Final translated English text

        Returns:
            Dictionary with analysis metrics
        """
        return {
            "original": original,
            "final": final,
            "similarity": self.calculate_similarity(original, final),
            "error_rate": self.calculate_error_rate(original, final),
            "word_count_variance": self.calculate_word_count_variance(original, final),
            "length_variance": self.calculate_length_variance(original, final),
            "edit_distance": self.calculate_levenshtein_distance(original, final),
            "normalized_edit_distance": self.calculate_normalized_edit_distance(original, final),
            "original_word_count": len(original.split()),
            "final_word_count": len(final.split()),
            "original_length": len(original),
            "final_length": len(final)
        }

    def analyze_results(self, results: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Analyze all translation results.

        Args:
            results: List of translation results from orchestrator

        Returns:
            List of analysis results
        """
        analyses = []

        for result in results:
            if result.get("success") and result.get("final_output"):
                analysis = self.analyze_translation(
                    original=result["input_text"],
                    final=result["final_output"]
                )
                analysis["sentence_number"] = result.get("sentence_number", 0)
                analyses.append(analysis)
            else:
                # Handle failed translations
                analyses.append({
                    "sentence_number": result.get("sentence_number", 0),
                    "original": result["input_text"],
                    "final": None,
                    "similarity": 0.0,
                    "error_rate": 1.0,
                    "word_count_variance": 0,
                    "length_variance": 0,
                    "edit_distance": 0,
                    "normalized_edit_distance": 1.0,
                    "original_word_count": len(result["input_text"].split()),
                    "final_word_count": 0,
                    "original_length": len(result["input_text"]),
                    "final_length": 0,
                    "failed": True
                })

        return analyses

    def calculate_statistics(self, analyses: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Calculate statistical summary of analyses.

        Args:
            analyses: List of analysis results

        Returns:
            Dictionary with statistics
        """
        # Filter out failed translations
        successful = [a for a in analyses if not a.get("failed", False)]

        if not successful:
            return {
                "count": 0,
                "error": "No successful translations to analyze"
            }

        error_rates = [a["error_rate"] for a in successful]
        similarities = [a["similarity"] for a in successful]
        word_variances = [a["word_count_variance"] for a in successful]
        edit_distances = [a["normalized_edit_distance"] for a in successful]

        return {
            "count": len(successful),
            "error_rate": {
                "mean": np.mean(error_rates),
                "median": np.median(error_rates),
                "std": np.std(error_rates),
                "min": np.min(error_rates),
                "max": np.max(error_rates)
            },
            "similarity": {
                "mean": np.mean(similarities),
                "median": np.median(similarities),
                "std": np.std(similarities),
                "min": np.min(similarities),
                "max": np.max(similarities)
            },
            "word_count_variance": {
                "mean": np.mean(word_variances),
                "median": np.median(word_variances),
                "std": np.std(word_variances),
                "min": np.min(word_variances),
                "max": np.max(word_variances)
            },
            "normalized_edit_distance": {
                "mean": np.mean(edit_distances),
                "median": np.median(edit_distances),
                "std": np.std(edit_distances),
                "min": np.min(edit_distances),
                "max": np.max(edit_distances)
            }
        }
