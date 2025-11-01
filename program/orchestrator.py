"""
LLM Orchestrator for Translation Chain
Manages the sequential execution of translation agents
"""
import logging
from typing import List, Dict, Any
from datetime import datetime
from agents import EnglishToRussianAgent, RussianToHebrewAgent, HebrewToEnglishAgent

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TranslationOrchestrator:
    """
    Orchestrator that manages the translation chain workflow.
    Coordinates execution of multiple translation agents in sequence.
    """

    def __init__(self, api_key: str = None):
        """
        Initialize the orchestrator with all translation agents.

        Args:
            api_key: OpenAI API key for all agents
        """
        self.logger = logging.getLogger(__name__)
        self.api_key = api_key

        # Initialize all agents
        try:
            self.logger.info("Initializing translation agents...")
            self.agents = {
                "english_to_russian": EnglishToRussianAgent(api_key=api_key),
                "russian_to_hebrew": RussianToHebrewAgent(api_key=api_key),
                "hebrew_to_english": HebrewToEnglishAgent(api_key=api_key)
            }
            self.logger.info("All agents initialized successfully")
        except Exception as e:
            self.logger.error(f"Failed to initialize agents: {str(e)}")
            raise

        # Define the translation chain
        self.chain = [
            "english_to_russian",
            "russian_to_hebrew",
            "hebrew_to_english"
        ]

    def execute_chain(self, input_text: str) -> Dict[str, Any]:
        """
        Execute the full translation chain.

        Args:
            input_text: Initial English text to translate

        Returns:
            Dictionary containing all translations and metadata
        """
        start_time = datetime.now()

        self.logger.info("=" * 80)
        self.logger.info("Starting Translation Chain Execution")
        self.logger.info("=" * 80)
        self.logger.info(f"Input text: {input_text}")

        results = {
            "success": True,
            "input_text": input_text,
            "chain_start_time": start_time.isoformat(),
            "translations": [],
            "final_output": None,
            "total_duration_seconds": 0,
            "error": None
        }

        current_text = input_text

        try:
            # Execute each agent in the chain
            for step_number, agent_key in enumerate(self.chain, 1):
                agent = self.agents[agent_key]

                self.logger.info("-" * 80)
                self.logger.info(f"Step {step_number}/{len(self.chain)}: {agent}")
                self.logger.info(f"Input: {current_text}")

                # Process translation with the current agent
                agent_result = agent.process(current_text)

                # Check if translation was successful
                if not agent_result["success"]:
                    self.logger.error(f"Agent {agent.name} failed: {agent_result['error']}")
                    results["success"] = False
                    results["error"] = f"Chain failed at step {step_number} ({agent.name}): {agent_result['error']}"
                    results["translations"].append(agent_result)
                    break

                # Store the result
                results["translations"].append(agent_result)
                current_text = agent_result["translated_text"]

                self.logger.info(f"Output: {current_text}")
                self.logger.info(f"Duration: {agent_result['duration_seconds']:.2f}s")

            # If successful, set the final output
            if results["success"]:
                results["final_output"] = current_text
                self.logger.info("-" * 80)
                self.logger.info("Translation Chain Completed Successfully!")
                self.logger.info(f"Final output: {current_text}")

        except Exception as e:
            self.logger.error(f"Unexpected error during chain execution: {str(e)}")
            results["success"] = False
            results["error"] = f"Unexpected error: {str(e)}"

        # Calculate total duration
        end_time = datetime.now()
        results["total_duration_seconds"] = (end_time - start_time).total_seconds()
        results["chain_end_time"] = end_time.isoformat()

        self.logger.info("=" * 80)
        self.logger.info(f"Total execution time: {results['total_duration_seconds']:.2f}s")
        self.logger.info("=" * 80)

        return results

    def get_translation_summary(self, results: Dict[str, Any]) -> str:
        """
        Generate a human-readable summary of the translation chain results.

        Args:
            results: Results dictionary from execute_chain

        Returns:
            Formatted summary string
        """
        summary_lines = []
        summary_lines.append("\n" + "=" * 80)
        summary_lines.append("TRANSLATION CHAIN SUMMARY")
        summary_lines.append("=" * 80)

        summary_lines.append(f"\nStatus: {'✓ SUCCESS' if results['success'] else '✗ FAILED'}")
        summary_lines.append(f"Total Duration: {results['total_duration_seconds']:.2f} seconds")

        summary_lines.append(f"\nOriginal Text (English):")
        summary_lines.append(f"  {results['input_text']}")

        if results["translations"]:
            summary_lines.append("\nTranslation Steps:")

            for i, translation in enumerate(results["translations"], 1):
                status = "✓" if translation["success"] else "✗"
                summary_lines.append(f"\n  Step {i}: {translation['agent_name']} {status}")
                summary_lines.append(f"    {translation['source_language']} → {translation['target_language']}")

                if translation["success"]:
                    summary_lines.append(f"    Result: {translation['translated_text']}")
                    summary_lines.append(f"    Duration: {translation['duration_seconds']:.2f}s")
                else:
                    summary_lines.append(f"    Error: {translation['error']}")

        if results["success"]:
            summary_lines.append(f"\nFinal Translation (back to English):")
            summary_lines.append(f"  {results['final_output']}")
        else:
            summary_lines.append(f"\nError: {results['error']}")

        summary_lines.append("\n" + "=" * 80)

        return "\n".join(summary_lines)

    def list_agents(self) -> List[str]:
        """
        Get list of all registered agents.

        Returns:
            List of agent names
        """
        return [str(agent) for agent in self.agents.values()]

    def get_chain_info(self) -> Dict[str, Any]:
        """
        Get information about the translation chain.

        Returns:
            Dictionary with chain configuration
        """
        return {
            "chain_length": len(self.chain),
            "agents": self.list_agents(),
            "chain_order": [
                f"{i+1}. {self.agents[key]}"
                for i, key in enumerate(self.chain)
            ]
        }
