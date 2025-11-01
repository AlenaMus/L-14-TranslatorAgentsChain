"""
Visualization Module
Creates graphs and charts for translation error analysis
"""
import matplotlib.pyplot as plt
import numpy as np
import os
from typing import List, Dict, Any
from datetime import datetime


class TranslationVisualizer:
    """Creates visualizations for translation error analysis."""

    def __init__(self, output_dir: str = "visualizations"):
        """
        Initialize the visualizer.

        Args:
            output_dir: Directory to save visualization files
        """
        # Set style
        plt.style.use('seaborn-v0_8-darkgrid')

        # Set output directory
        self.output_dir = output_dir

        # Create output directory if it doesn't exist
        os.makedirs(self.output_dir, exist_ok=True)

    def plot_error_rates(self, analyses: List[Dict[str, Any]], output_file: str = None) -> str:
        """
        Plot error rates for each sentence.
        Y-axis: Error rate (0 to 1)
        X-axis: Sentence number

        Args:
            analyses: List of analysis results
            output_file: Output filename (optional)

        Returns:
            Filename where graph was saved
        """
        # Filter successful translations
        successful = [a for a in analyses if not a.get("failed", False)]

        if not successful:
            print("No successful translations to visualize")
            return None

        # Extract data
        sentence_numbers = [a["sentence_number"] for a in successful]
        error_rates = [a["error_rate"] for a in successful]

        # Create figure
        fig, ax = plt.subplots(figsize=(14, 6))

        # Plot error rates
        ax.plot(sentence_numbers, error_rates, 'b-', linewidth=1, alpha=0.6, label='Error Rate')
        ax.scatter(sentence_numbers, error_rates, c='blue', s=30, alpha=0.5)

        # Add mean line
        mean_error = np.mean(error_rates)
        ax.axhline(y=mean_error, color='r', linestyle='--', linewidth=2,
                   label=f'Mean Error Rate: {mean_error:.3f}')

        # Styling
        ax.set_xlabel('Sentence Number', fontsize=12, fontweight='bold')
        ax.set_ylabel('Error Rate', fontsize=12, fontweight='bold')
        ax.set_title('Translation Error Rate by Sentence\n(English → Russian → Hebrew → English)',
                     fontsize=14, fontweight='bold')
        ax.legend(loc='upper right')
        ax.grid(True, alpha=0.3)
        ax.set_ylim(0, 1)

        plt.tight_layout()

        # Save figure
        if output_file is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = f"error_rate_graph_{timestamp}.png"

        # Add output directory to path
        output_path = os.path.join(self.output_dir, output_file)

        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"✓ Error rate graph saved to: {output_path}")
        plt.close()

        return output_path

    def plot_comprehensive_analysis(self, analyses: List[Dict[str, Any]], output_file: str = None) -> str:
        """
        Create comprehensive multi-panel visualization.

        Args:
            analyses: List of analysis results
            output_file: Output filename (optional)

        Returns:
            Filename where graph was saved
        """
        # Filter successful translations
        successful = [a for a in analyses if not a.get("failed", False)]

        if not successful:
            print("No successful translations to visualize")
            return None

        # Extract data
        sentence_numbers = [a["sentence_number"] for a in successful]
        error_rates = [a["error_rate"] for a in successful]
        similarities = [a["similarity"] for a in successful]
        word_variances = [a["word_count_variance"] for a in successful]
        edit_distances = [a["normalized_edit_distance"] for a in successful]

        # Create figure with subplots
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('Comprehensive Translation Analysis\n(English → Russian → Hebrew → English)',
                     fontsize=16, fontweight='bold')

        # 1. Error Rate
        ax1 = axes[0, 0]
        ax1.plot(sentence_numbers, error_rates, 'b-', linewidth=1, alpha=0.6)
        ax1.scatter(sentence_numbers, error_rates, c='blue', s=20, alpha=0.5)
        mean_error = np.mean(error_rates)
        ax1.axhline(y=mean_error, color='r', linestyle='--', linewidth=2,
                    label=f'Mean: {mean_error:.3f}')
        ax1.set_xlabel('Sentence Number', fontweight='bold')
        ax1.set_ylabel('Error Rate', fontweight='bold')
        ax1.set_title('Error Rate per Sentence', fontweight='bold')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        ax1.set_ylim(0, 1)

        # 2. Similarity Score
        ax2 = axes[0, 1]
        ax2.plot(sentence_numbers, similarities, 'g-', linewidth=1, alpha=0.6)
        ax2.scatter(sentence_numbers, similarities, c='green', s=20, alpha=0.5)
        mean_sim = np.mean(similarities)
        ax2.axhline(y=mean_sim, color='r', linestyle='--', linewidth=2,
                    label=f'Mean: {mean_sim:.3f}')
        ax2.set_xlabel('Sentence Number', fontweight='bold')
        ax2.set_ylabel('Similarity Score', fontweight='bold')
        ax2.set_title('Similarity Score per Sentence', fontweight='bold')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        ax2.set_ylim(0, 1)

        # 3. Word Count Variance
        ax3 = axes[1, 0]
        ax3.bar(sentence_numbers, word_variances, color='orange', alpha=0.6, width=0.8)
        mean_var = np.mean(word_variances)
        ax3.axhline(y=mean_var, color='r', linestyle='--', linewidth=2,
                    label=f'Mean: {mean_var:.2f}')
        ax3.set_xlabel('Sentence Number', fontweight='bold')
        ax3.set_ylabel('Word Count Difference', fontweight='bold')
        ax3.set_title('Word Count Variance per Sentence', fontweight='bold')
        ax3.legend()
        ax3.grid(True, alpha=0.3, axis='y')

        # 4. Normalized Edit Distance
        ax4 = axes[1, 1]
        ax4.plot(sentence_numbers, edit_distances, 'm-', linewidth=1, alpha=0.6)
        ax4.scatter(sentence_numbers, edit_distances, c='purple', s=20, alpha=0.5)
        mean_edit = np.mean(edit_distances)
        ax4.axhline(y=mean_edit, color='r', linestyle='--', linewidth=2,
                    label=f'Mean: {mean_edit:.3f}')
        ax4.set_xlabel('Sentence Number', fontweight='bold')
        ax4.set_ylabel('Normalized Edit Distance', fontweight='bold')
        ax4.set_title('Edit Distance per Sentence', fontweight='bold')
        ax4.legend()
        ax4.grid(True, alpha=0.3)
        ax4.set_ylim(0, 1)

        plt.tight_layout()

        # Save figure
        if output_file is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = f"comprehensive_analysis_{timestamp}.png"

        # Add output directory to path
        output_path = os.path.join(self.output_dir, output_file)

        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"✓ Comprehensive analysis graph saved to: {output_path}")
        plt.close()

        return output_path

    def plot_error_distribution(self, analyses: List[Dict[str, Any]], output_file: str = None) -> str:
        """
        Plot distribution of error rates as histogram.

        Args:
            analyses: List of analysis results
            output_file: Output filename (optional)

        Returns:
            Filename where graph was saved
        """
        # Filter successful translations
        successful = [a for a in analyses if not a.get("failed", False)]

        if not successful:
            print("No successful translations to visualize")
            return None

        # Extract error rates
        error_rates = [a["error_rate"] for a in successful]

        # Create figure
        fig, ax = plt.subplots(figsize=(10, 6))

        # Plot histogram
        n, bins, patches = ax.hist(error_rates, bins=20, color='skyblue',
                                    edgecolor='black', alpha=0.7)

        # Add statistics
        mean_error = np.mean(error_rates)
        median_error = np.median(error_rates)
        std_error = np.std(error_rates)

        ax.axvline(mean_error, color='red', linestyle='--', linewidth=2,
                   label=f'Mean: {mean_error:.3f}')
        ax.axvline(median_error, color='green', linestyle='--', linewidth=2,
                   label=f'Median: {median_error:.3f}')

        # Styling
        ax.set_xlabel('Error Rate', fontsize=12, fontweight='bold')
        ax.set_ylabel('Frequency', fontsize=12, fontweight='bold')
        ax.set_title(f'Error Rate Distribution\nStd Dev: {std_error:.3f}',
                     fontsize=14, fontweight='bold')
        ax.legend()
        ax.grid(True, alpha=0.3, axis='y')

        plt.tight_layout()

        # Save figure
        if output_file is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = f"error_distribution_{timestamp}.png"

        # Add output directory to path
        output_path = os.path.join(self.output_dir, output_file)

        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"✓ Error distribution graph saved to: {output_path}")
        plt.close()

        return output_path

    def create_all_visualizations(self, analyses: List[Dict[str, Any]], prefix: str = None) -> Dict[str, str]:
        """
        Create all visualization types.

        Args:
            analyses: List of analysis results
            prefix: Prefix for output filenames (optional)

        Returns:
            Dictionary with filenames of created graphs
        """
        if prefix:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            error_file = f"{prefix}_error_rate_{timestamp}.png"
            comprehensive_file = f"{prefix}_comprehensive_{timestamp}.png"
            distribution_file = f"{prefix}_distribution_{timestamp}.png"
        else:
            error_file = None
            comprehensive_file = None
            distribution_file = None

        print("\nGenerating visualizations...")

        return {
            "error_rate": self.plot_error_rates(analyses, error_file),
            "comprehensive": self.plot_comprehensive_analysis(analyses, comprehensive_file),
            "distribution": self.plot_error_distribution(analyses, distribution_file)
        }
