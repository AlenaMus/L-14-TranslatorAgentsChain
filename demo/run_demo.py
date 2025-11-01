#!/usr/bin/env python3
"""
Demo Script - Translation Chain Demonstration
Runs sample translations and saves results to the demo folder
"""
import sys
import os

# Add parent directory to path to import main modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from program.orchestrator import TranslationOrchestrator
from program.config import config
from datetime import datetime


def print_banner():
    """Print demo banner."""
    banner = """
╔═══════════════════════════════════════════════════════════════╗
║                    TRANSLATION DEMO                           ║
║          English → Russian → Hebrew → English                 ║
╚═══════════════════════════════════════════════════════════════╝
    """
    print(banner)


def run_single_demo(orchestrator, sentence):
    """Run a single translation demo."""
    print(f"\n{'=' * 80}")
    print(f"Input: {sentence}")
    print('=' * 80)

    results = orchestrator.execute_chain(sentence)

    if results["success"]:
        print(f"\n✓ Translation successful!")
        print(f"\nTranslation Chain:")
        for translation in results["translations"]:
            print(f"  {translation['source_language']} → {translation['target_language']}:")
            print(f"    {translation['translated_text']}")

        print(f"\nFinal Result: {results['final_output']}")
        print(f"Duration: {results['total_duration_seconds']:.2f}s")
    else:
        print(f"\n✗ Translation failed: {results['error']}")

    return results


def save_demo_results(results_list, filename):
    """Save demo results to a text file."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filepath = os.path.join("demo", "results", f"{filename}_{timestamp}.txt")

    with open(filepath, "w", encoding="utf-8") as f:
        f.write("=" * 80 + "\n")
        f.write("TRANSLATION CHAIN DEMO RESULTS\n")
        f.write("=" * 80 + "\n\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Total Sentences: {len(results_list)}\n\n")

        for idx, result in enumerate(results_list, 1):
            f.write(f"\n{'=' * 80}\n")
            f.write(f"Sentence #{idx}\n")
            f.write(f"{'=' * 80}\n\n")
            f.write(f"Input: {result['input_text']}\n\n")

            if result["success"]:
                f.write("Translation Steps:\n")
                for translation in result["translations"]:
                    f.write(f"\n  {translation['source_language']} → {translation['target_language']}:\n")
                    f.write(f"    {translation['translated_text']}\n")

                f.write(f"\nFinal Output: {result['final_output']}\n")
                f.write(f"Duration: {result['total_duration_seconds']:.2f}s\n")
            else:
                f.write(f"Status: FAILED\n")
                f.write(f"Error: {result['error']}\n")

    print(f"\n✓ Demo results saved to: {filepath}")
    return filepath


def main():
    """Main demo entry point."""
    print_banner()

    # Validate configuration
    if not config.validate():
        print("\n✗ Configuration Error!")
        print("OpenAI API key not found.")
        print("\nPlease set your API key:")
        print("  export OPENAI_API_KEY='your-key-here'")
        print("  or create a .env file in the parent directory")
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

    # Demo sentences
    demo_sentences = [
        "The girl went to school on the rainy day",
        "Hello, how are you today?",
        "The weather is beautiful and sunny",
        "I love learning new programming languages",
        "Artificial intelligence is transforming the world"
    ]

    print(f"Running demo with {len(demo_sentences)} sample sentences...")
    print("=" * 80)

    results_list = []

    # Process each demo sentence
    for sentence in demo_sentences:
        result = run_single_demo(orchestrator, sentence)
        results_list.append(result)

    # Save results
    print("\n" + "=" * 80)
    print("Saving demo results...")
    save_demo_results(results_list, "demo_output")

    # Print summary
    successful = sum(1 for r in results_list if r["success"])
    total_time = sum(r["total_duration_seconds"] for r in results_list)

    print("\n" + "=" * 80)
    print("DEMO SUMMARY")
    print("=" * 80)
    print(f"Total Sentences: {len(results_list)}")
    print(f"Successful: {successful}")
    print(f"Failed: {len(results_list) - successful}")
    print(f"Total Time: {total_time:.2f}s")
    print(f"Average Time per Sentence: {total_time / len(results_list):.2f}s")
    print("=" * 80)

    print("\n✓ Demo complete!")
    print("\nDemo files location: demo/")
    print("  - results/     : Translation output files")
    print("  - visualizations/ : Error analysis graphs (from bulk runs)")
    print("  - sample_inputs/ : Sample input files")


if __name__ == "__main__":
    main()
