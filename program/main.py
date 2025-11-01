"""
Main Application Entry Point
Agents Chain Orchestration System - Translation Chain Demo
"""
import sys
import os
from .orchestrator import TranslationOrchestrator
from .config import config


def print_banner():
    """Print application banner."""
    banner = """
╔═══════════════════════════════════════════════════════════════╗
║     Agents Chain Orchestration - Translation System          ║
║     English → Russian → Hebrew → English                      ║
╚═══════════════════════════════════════════════════════════════╝
    """
    print(banner)


def run_interactive_mode(orchestrator: TranslationOrchestrator):
    """
    Run the application in interactive mode.

    Args:
        orchestrator: Initialized translation orchestrator
    """
    print("\nInteractive Mode - Enter text to translate through the chain")
    print("Commands:")
    print("  - Type 'quit' or 'exit' to exit")
    print("  - Type 'info' to see chain information")
    print("  - Enter any English text to start translation\n")

    while True:
        try:
            user_input = input("\nEnter English text (or command): ").strip()

            if not user_input:
                print("Please enter some text.")
                continue

            if user_input.lower() in ['quit', 'exit', 'q']:
                print("\nExiting... Goodbye!")
                break

            if user_input.lower() == 'info':
                chain_info = orchestrator.get_chain_info()
                print("\nTranslation Chain Information:")
                print(f"  Chain Length: {chain_info['chain_length']} agents")
                print("\n  Chain Order:")
                for step in chain_info['chain_order']:
                    print(f"    {step}")
                continue

            # Execute the translation chain
            print("\nExecuting translation chain...")
            results = orchestrator.execute_chain(user_input)

            # Display summary
            summary = orchestrator.get_translation_summary(results)
            print(summary)

        except KeyboardInterrupt:
            print("\n\nInterrupted by user. Exiting...")
            break
        except Exception as e:
            print(f"\nError: {str(e)}")
            print("Please try again.")


def run_single_translation(orchestrator: TranslationOrchestrator, text: str):
    """
    Run a single translation and exit.

    Args:
        orchestrator: Initialized translation orchestrator
        text: Text to translate
    """
    print(f"\nTranslating: {text}\n")
    results = orchestrator.execute_chain(text)
    summary = orchestrator.get_translation_summary(results)
    print(summary)

    # Exit with appropriate code
    sys.exit(0 if results["success"] else 1)


def main():
    """Main application entry point."""
    print_banner()

    # Validate configuration
    if not config.validate():
        print("\n✗ Configuration Error!")
        print("OpenAI API key not found.")
        print("\nPlease set your API key in one of these ways:")
        print("  1. Set environment variable: export OPENAI_API_KEY='your-key-here'")
        print("  2. Create a .env file (see .env.example)")
        print("\nGet your API key from: https://platform.openai.com/api-keys")
        sys.exit(1)

    print("✓ Configuration validated")

    # Initialize orchestrator
    try:
        print("Initializing translation orchestrator...")
        orchestrator = TranslationOrchestrator(api_key=config.get_api_key())
        print("✓ Orchestrator initialized successfully\n")
    except Exception as e:
        print(f"\n✗ Failed to initialize orchestrator: {str(e)}")
        sys.exit(1)

    # Check command line arguments
    if len(sys.argv) > 1:
        # Single translation mode with text from command line
        text = " ".join(sys.argv[1:])
        run_single_translation(orchestrator, text)
    else:
        # Interactive mode
        run_interactive_mode(orchestrator)


if __name__ == "__main__":
    main()
