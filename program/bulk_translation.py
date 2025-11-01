"""
Bulk Translation Program
Generates 100 sentences and translates them through the agent chain
"""
import sys
import json
from datetime import datetime
from typing import List, Dict, Any
from .orchestrator import TranslationOrchestrator
from .sentence_generator import SentenceGenerator
from .error_analysis import TranslationErrorAnalyzer
from .visualization import TranslationVisualizer
from .config import config


class BulkTranslationProcessor:
    """Processes multiple sentences through the translation chain."""

    def __init__(self, orchestrator: TranslationOrchestrator):
        """
        Initialize the bulk processor.

        Args:
            orchestrator: Initialized translation orchestrator
        """
        self.orchestrator = orchestrator
        self.results = []

    def process_sentences(self, sentences: List[str], show_progress: bool = True) -> List[Dict[str, Any]]:
        """
        Process multiple sentences through the translation chain.

        Args:
            sentences: List of English sentences to translate
            show_progress: Whether to show progress output

        Returns:
            List of translation results
        """
        total = len(sentences)
        self.results = []

        if show_progress:
            print(f"\nProcessing {total} sentences through the translation chain...")
            print("=" * 80)

        for idx, sentence in enumerate(sentences, 1):
            if show_progress:
                print(f"\n[{idx}/{total}] Processing: {sentence}")

            # Execute translation chain
            result = self.orchestrator.execute_chain(sentence)

            # Add sentence number to result
            result["sentence_number"] = idx

            # Store result
            self.results.append(result)

            # Show brief status
            if show_progress:
                if result["success"]:
                    print(f"  ✓ Success - Final: {result['final_output']}")
                else:
                    print(f"  ✗ Failed - Error: {result['error']}")

        if show_progress:
            print("\n" + "=" * 80)
            print("Processing complete!")

        return self.results

    def get_statistics(self) -> Dict[str, Any]:
        """
        Calculate statistics from the translation results.

        Returns:
            Dictionary with statistics
        """
        if not self.results:
            return {}

        total = len(self.results)
        successful = sum(1 for r in self.results if r["success"])
        failed = total - successful

        total_duration = sum(r["total_duration_seconds"] for r in self.results)
        avg_duration = total_duration / total if total > 0 else 0

        # Calculate per-agent statistics
        agent_stats = {}
        for result in self.results:
            if result["success"]:
                for translation in result["translations"]:
                    agent_name = translation["agent_name"]
                    if agent_name not in agent_stats:
                        agent_stats[agent_name] = {
                            "total_duration": 0,
                            "count": 0
                        }
                    agent_stats[agent_name]["total_duration"] += translation["duration_seconds"]
                    agent_stats[agent_name]["count"] += 1

        # Calculate averages
        for agent_name in agent_stats:
            count = agent_stats[agent_name]["count"]
            agent_stats[agent_name]["avg_duration"] = (
                agent_stats[agent_name]["total_duration"] / count if count > 0 else 0
            )

        return {
            "total_sentences": total,
            "successful": successful,
            "failed": failed,
            "success_rate": (successful / total * 100) if total > 0 else 0,
            "total_duration_seconds": total_duration,
            "avg_duration_per_sentence": avg_duration,
            "agent_statistics": agent_stats
        }

    def print_summary(self, error_stats: Dict[str, Any] = None):
        """Print a summary of the translation results."""
        stats = self.get_statistics()

        print("\n" + "=" * 80)
        print("BULK TRANSLATION SUMMARY")
        print("=" * 80)

        print(f"\nOverall Statistics:")
        print(f"  Total Sentences: {stats['total_sentences']}")
        print(f"  Successful: {stats['successful']} ({stats['success_rate']:.1f}%)")
        print(f"  Failed: {stats['failed']}")
        print(f"  Total Duration: {stats['total_duration_seconds']:.2f} seconds")
        print(f"  Average Duration per Sentence: {stats['avg_duration_per_sentence']:.2f} seconds")

        if stats.get("agent_statistics"):
            print(f"\nAgent Performance:")
            for agent_name, agent_stats in stats["agent_statistics"].items():
                print(f"  {agent_name}:")
                print(f"    Processed: {agent_stats['count']} sentences")
                print(f"    Avg Duration: {agent_stats['avg_duration']:.2f}s")

        # Add error analysis statistics
        if error_stats and error_stats.get("count", 0) > 0:
            print(f"\nError Analysis Statistics:")
            print(f"  Analyzed Sentences: {error_stats['count']}")

            print(f"\n  Error Rate (1 - similarity):")
            print(f"    Mean: {error_stats['error_rate']['mean']:.4f}")
            print(f"    Median: {error_stats['error_rate']['median']:.4f}")
            print(f"    Std Dev: {error_stats['error_rate']['std']:.4f}")
            print(f"    Range: [{error_stats['error_rate']['min']:.4f}, {error_stats['error_rate']['max']:.4f}]")

            print(f"\n  Similarity Score:")
            print(f"    Mean: {error_stats['similarity']['mean']:.4f}")
            print(f"    Median: {error_stats['similarity']['median']:.4f}")
            print(f"    Std Dev: {error_stats['similarity']['std']:.4f}")

            print(f"\n  Word Count Variance:")
            print(f"    Mean: {error_stats['word_count_variance']['mean']:.2f} words")
            print(f"    Median: {error_stats['word_count_variance']['median']:.2f} words")

        print("\n" + "=" * 80)

    def save_results(self, filename: str = None):
        """
        Save results to a JSON file.

        Args:
            filename: Output filename (default: auto-generated with timestamp)
        """
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"translation_results_{timestamp}.json"

        output = {
            "metadata": {
                "timestamp": datetime.now().isoformat(),
                "total_sentences": len(self.results)
            },
            "statistics": self.get_statistics(),
            "results": self.results
        }

        with open(filename, "w", encoding="utf-8") as f:
            json.dump(output, f, indent=2, ensure_ascii=False)

        print(f"\n✓ Results saved to: {filename}")

    def save_csv_summary(self, filename: str = None):
        """
        Save a CSV summary of translations.

        Args:
            filename: Output filename (default: auto-generated with timestamp)
        """
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"translation_summary_{timestamp}.csv"

        import csv

        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)

            # Write header
            writer.writerow([
                "Sentence #",
                "Status",
                "Original (English)",
                "Russian",
                "Hebrew",
                "Final (English)",
                "Duration (s)",
                "Error"
            ])

            # Write data
            for result in self.results:
                sentence_num = result["sentence_number"]
                status = "Success" if result["success"] else "Failed"
                original = result["input_text"]
                duration = result["total_duration_seconds"]
                error = result.get("error", "")

                russian = ""
                hebrew = ""
                final = result.get("final_output", "")

                if result.get("translations"):
                    for translation in result["translations"]:
                        if translation["agent_name"] == "EnglishToRussian":
                            russian = translation.get("translated_text", "")
                        elif translation["agent_name"] == "RussianToHebrew":
                            hebrew = translation.get("translated_text", "")

                writer.writerow([
                    sentence_num,
                    status,
                    original,
                    russian,
                    hebrew,
                    final,
                    f"{duration:.2f}",
                    error
                ])

        print(f"✓ CSV summary saved to: {filename}")

    def save_detailed_translations(self, filename: str = "translations.txt"):
        """
        Save detailed translations for each sentence to a text file.

        Args:
            filename: Output filename (default: translations.txt)
        """
        with open(filename, "w", encoding="utf-8") as f:
            f.write("=" * 80 + "\n")
            f.write("DETAILED TRANSLATION RESULTS\n")
            f.write("=" * 80 + "\n\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Total Sentences: {len(self.results)}\n\n")

            for result in self.results:
                sentence_num = result["sentence_number"]
                f.write(f"\n{'=' * 80}\n")
                f.write(f"Sentence #{sentence_num}\n")
                f.write(f"{'=' * 80}\n\n")

                f.write(f"Original (English):\n  {result['input_text']}\n\n")

                if result["success"]:
                    f.write("Translation Chain:\n\n")

                    for translation in result["translations"]:
                        agent_name = translation["agent_name"]
                        source_lang = translation["source_language"]
                        target_lang = translation["target_language"]
                        translated = translation.get("translated_text", "")
                        duration = translation.get("duration_seconds", 0)

                        f.write(f"  Step: {agent_name}\n")
                        f.write(f"  {source_lang} → {target_lang}\n")
                        f.write(f"  Result: {translated}\n")
                        f.write(f"  Duration: {duration:.2f}s\n\n")

                    f.write(f"Final Translation (back to English):\n  {result['final_output']}\n\n")
                    f.write(f"Total Duration: {result['total_duration_seconds']:.2f}s\n")
                    f.write(f"Status: ✓ SUCCESS\n")
                else:
                    f.write(f"Status: ✗ FAILED\n")
                    f.write(f"Error: {result.get('error', 'Unknown error')}\n")

        print(f"✓ Detailed translations saved to: {filename}")


def main():
    """Main entry point for bulk translation."""
    print("=" * 80)
    print("BULK TRANSLATION PROGRAM")
    print("Generating 40 sentences and translating through agent chain")
    print("=" * 80)

    # Validate configuration
    if not config.validate():
        print("\n✗ Configuration Error!")
        print("OpenAI API key not found.")
        print("\nPlease set your API key:")
        print("  export OPENAI_API_KEY='your-key-here'")
        sys.exit(1)

    print("✓ Configuration validated")

    # Initialize orchestrator
    try:
        print("Initializing translation orchestrator...")
        orchestrator = TranslationOrchestrator(api_key=config.get_api_key())
        print("✓ Orchestrator initialized\n")
    except Exception as e:
        print(f"\n✗ Failed to initialize orchestrator: {str(e)}")
        sys.exit(1)

    # Generate sentences
    print("Generating 40 sentences (10-20 words each)...")
    generator = SentenceGenerator()
    sentences = generator.generate_sentences(count=40, min_words=10, max_words=20)
    print(f"✓ Generated {len(sentences)} sentences\n")

    # Show first 3 examples
    print("Example sentences:")
    for i, sentence in enumerate(sentences[:3], 1):
        word_count = len(sentence.split())
        print(f"  {i}. {sentence} ({word_count} words)")
    print(f"  ... and {len(sentences) - 3} more\n")

    # Process translations
    processor = BulkTranslationProcessor(orchestrator)

    try:
        processor.process_sentences(sentences, show_progress=True)
    except KeyboardInterrupt:
        print("\n\nInterrupted by user. Saving partial results...")
    except Exception as e:
        print(f"\n✗ Error during processing: {str(e)}")

    # Perform error analysis
    print("\nPerforming error analysis...")
    analyzer = TranslationErrorAnalyzer()
    analyses = analyzer.analyze_results(processor.results)
    error_stats = analyzer.calculate_statistics(analyses)
    print("✓ Error analysis complete")

    # Display summary with error stats
    processor.print_summary(error_stats)

    # Save results
    print("\nSaving results...")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    processor.save_results()
    processor.save_csv_summary()
    processor.save_detailed_translations("translations.txt")

    # Save error analysis to CSV
    error_csv = f"error_analysis_{timestamp}.csv"

    import csv
    with open(error_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "Sentence #",
            "Original",
            "Final",
            "Error Rate",
            "Similarity",
            "Word Count Variance",
            "Edit Distance",
            "Normalized Edit Distance"
        ])

        for analysis in analyses:
            if not analysis.get("failed"):
                writer.writerow([
                    analysis["sentence_number"],
                    analysis["original"],
                    analysis["final"],
                    f"{analysis['error_rate']:.4f}",
                    f"{analysis['similarity']:.4f}",
                    analysis["word_count_variance"],
                    analysis["edit_distance"],
                    f"{analysis['normalized_edit_distance']:.4f}"
                ])

    print(f"✓ Error analysis saved to: {error_csv}")

    # Generate visualizations
    visualizer = TranslationVisualizer(output_dir="visualizations")
    graph_files = visualizer.create_all_visualizations(analyses, prefix="translation")

    # Create translations_and_graphs folder and organize files
    print("\nOrganizing results into translations_and_graphs folder...")
    import os
    import shutil

    output_folder = "translations_and_graphs"
    os.makedirs(output_folder, exist_ok=True)

    # Move translations.txt
    if os.path.exists("translations.txt"):
        shutil.move("translations.txt", os.path.join(output_folder, "translations.txt"))
        print(f"✓ Moved translations.txt to {output_folder}/")

    # Move visualization PNG files
    if os.path.exists("visualizations"):
        for filename in os.listdir("visualizations"):
            if filename.startswith("translation") and filename.endswith(".png"):
                src = os.path.join("visualizations", filename)
                dst = os.path.join(output_folder, filename)
                shutil.copy2(src, dst)
        print(f"✓ Copied visualization graphs to {output_folder}/")

    print("\n✓ Bulk translation complete!")
    print("\nGenerated files:")
    print(f"  - Translation results (JSON) - in main directory")
    print(f"  - Translation summary (CSV) - in main directory")
    print(f"  - Error analysis (CSV) - in main directory")
    print(f"\n✓ Translations and graphs organized in: {output_folder}/")
    print(f"  - translations.txt")
    print(f"  - translation_error_rate_*.png")
    print(f"  - translation_comprehensive_*.png")
    print(f"  - translation_distribution_*.png")


if __name__ == "__main__":
    main()
