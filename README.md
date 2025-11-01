# Agents Chain Orchestration - Translation System

A multi-agent translation system demonstrating agent chaining and orchestration. The system translates text through a chain of language transformations: **English → Russian → Hebrew → English**, managed by a central LLM orchestrator.

## Overview

This project showcases:
- **Agent Chaining**: Sequential execution of specialized translation agents
- **LLM Orchestration**: Central coordinator managing workflow and data flow
- **Error Handling**: Robust error management at each step
- **Logging**: Comprehensive logging of all operations

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    LLM Orchestrator                         │
│            (Manages workflow and coordination)              │
└──────────────┬──────────────┬──────────────┬────────────────┘
               │              │              │
               ▼              ▼              ▼
         ┌──────────┐   ┌──────────┐   ┌──────────┐
         │ Agent 1  │   │ Agent 2  │   │ Agent 3  │
         │ English  │   │ Russian  │   │ Hebrew   │
         │    →     │ → │    →     │ → │    →     │
         │ Russian  │   │ Hebrew   │   │ English  │
         └──────────┘   └──────────┘   └──────────┘
```

## Components

### 1. Base Agent (`base_agent.py`)
Abstract base class providing:
- Common interface for all agents
- Input validation
- Error handling
- Logging and metadata tracking

### 2. Translation Agents
- **EnglishToRussianAgent** (`english_to_russian_agent.py`): Translates English to Russian
- **RussianToHebrewAgent** (`russian_to_hebrew_agent.py`): Translates Russian to Hebrew
- **HebrewToEnglishAgent** (`hebrew_to_english_agent.py`): Translates Hebrew to English

### 3. Orchestrator (`orchestrator.py`)
Central coordinator that:
- Manages agent registry
- Executes translation chain sequentially
- Handles errors and provides feedback
- Generates execution summaries

### 4. Configuration (`config.py`)
Manages API keys and settings from environment variables.

### 5. Main Application (`main.py`)
Entry point supporting:
- Interactive mode for multiple translations
- Single translation mode via command line
- Chain information display

## Installation

### Prerequisites
- Python 3.8 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

### Setup Steps

1. **Clone or navigate to the project directory**
   ```bash
   cd AgentsChainOrchestration
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv

   # On Windows
   venv\Scripts\activate

   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure API Key**

   **Option 1: Environment Variable**
   ```bash
   # On Windows
   set OPENAI_API_KEY=your_api_key_here

   # On macOS/Linux
   export OPENAI_API_KEY=your_api_key_here
   ```

   **Option 2: .env File**
   ```bash
   # Copy the example file
   cp .env.example .env

   # Edit .env and add your API key
   # OPENAI_API_KEY=your_api_key_here
   ```

## Usage

### Step-by-Step Testing Guide

**Complete workflow to test the translation chain and see error/variance analysis:**

1. **Install and configure** (one-time setup):
   ```bash
   # Navigate to project folder
   cd AgentsChainOrchestration

   # Install dependencies
   pip install -r requirements.txt

   # Set your OpenAI API key
   export OPENAI_API_KEY='your-api-key-here'
   ```

2. **Run the bulk translation program**:
   ```bash
   python bulk_translation.py
   ```
   - Wait 4-5 minutes for 100 sentences to process
   - Watch console output for progress and statistics

3. **Review the results**:
   ```bash
   # Check the generated CSV files (in main directory)
   ls -lh *.csv *.json

   # View the error analysis
   cat error_analysis_*.csv | head -20

   # Open the visualizations folder
   cd visualizations
   ls -lh *.png
   ```

4. **View the error graphs**:
   - Open `visualizations/translation_error_rate_*.png` - Main error graph
   - Open `visualizations/translation_comprehensive_*.png` - 4-panel analysis
   - Open `visualizations/translation_distribution_*.png` - Error distribution

**That's it!** You now have complete error and variance analysis with visualizations.

---

### Quick Start - Test Translation and Error Analysis

The fastest way to test the translation chain and see error/variance analysis:

```bash
python bulk_translation.py
```

**What it does:**
1. Generates 100 random English sentences (10-20 words each)
2. Translates each through the complete agent chain: English → Russian → Hebrew → English
3. Calculates error and variance between original and final English
4. Creates visualizations showing error rates
5. Saves results to CSV and generates graphs

**Expected runtime:** 4-5 minutes (300 API calls)

**Output files:**
- `translation_results_TIMESTAMP.json` - Complete translation data
- `translation_summary_TIMESTAMP.csv` - All translations in table format
- `error_analysis_TIMESTAMP.csv` - Error metrics for each sentence
- `visualizations/translation_error_rate_TIMESTAMP.png` - **Error graph (Y: error, X: sentence #)**
- `visualizations/translation_comprehensive_TIMESTAMP.png` - 4-panel analysis
- `visualizations/translation_distribution_TIMESTAMP.png` - Error distribution

**After running, check the `visualizations/` folder for PNG graphs!**

---

### Interactive Mode - Test Individual Sentences

Run the application without arguments to enter interactive mode:

```bash
python main.py
```

In interactive mode, you can:
- Enter English text to translate through the chain
- See all intermediate translations (Russian, Hebrew)
- View the final English output
- Type `info` to see chain configuration
- Type `quit` or `exit` to exit

**Example Session:**
```
Enter English text (or command): Hello, how are you today?

Executing translation chain...

================================================================================
TRANSLATION CHAIN SUMMARY
================================================================================

Status: ✓ SUCCESS
Total Duration: 3.45 seconds

Original Text (English):
  Hello, how are you today?

Translation Steps:

  Step 1: EnglishToRussian ✓
    English → Russian
    Result: Здравствуйте, как вы сегодня?
    Duration: 1.23s

  Step 2: RussianToHebrew ✓
    Russian → Hebrew
    Result: שלום, מה שלומך היום?
    Duration: 1.15s

  Step 3: HebrewToEnglish ✓
    Hebrew → English
    Result: Hello, how are you today?
    Duration: 1.07s

Final Translation (back to English):
  Hello, how are you today?

================================================================================
```

### Single Translation Mode

Pass text as command-line arguments for a single translation:

```bash
python main.py "The weather is beautiful today"
```

This will execute the translation chain once and exit.

### Programmatic Usage

You can also use the system programmatically in your own Python code:

```python
from orchestrator import TranslationOrchestrator

# Initialize orchestrator
orchestrator = TranslationOrchestrator(api_key="your-api-key")

# Execute translation chain
results = orchestrator.execute_chain("Hello world")

# Get formatted summary
summary = orchestrator.get_translation_summary(results)
print(summary)

# Access results programmatically
if results["success"]:
    print(f"Final translation: {results['final_output']}")

    # Access individual translations
    for translation in results["translations"]:
        print(f"{translation['agent_name']}: {translation['translated_text']}")
else:
    print(f"Error: {results['error']}")
```

## Understanding Error Analysis Results

When you run `python bulk_translation.py`, the program analyzes translation quality by comparing:
- **Input**: Original English sentence
- **Output**: Final English sentence (after English → Russian → Hebrew → English)

### Error Metrics Explained

**1. Error Rate** (Lower is better)
- Range: 0.0 (perfect) to 1.0 (completely different)
- Formula: 1 - Similarity Score
- Shows how much the translation differs from original
- Example: 0.15 = 15% difference from original

**2. Similarity Score** (Higher is better)
- Range: 0.0 to 1.0
- Measures text similarity using sequence matching
- Example: 0.85 = 85% similar to original

**3. Word Count Variance**
- Absolute difference in number of words
- Shows if translations add or remove words
- Example: Original has 12 words, final has 14 words = variance of 2

**4. Edit Distance** (Levenshtein Distance)
- Minimum number of character edits needed to transform input to output
- Counts insertions, deletions, and substitutions
- Lower values indicate more similar texts

### Sample Console Output

```
================================================================================
BULK TRANSLATION SUMMARY
================================================================================

Overall Statistics:
  Total Sentences: 100
  Successful: 100 (100.0%)
  Failed: 0
  Total Duration: 245.67 seconds
  Average Duration per Sentence: 2.46 seconds

Error Analysis Statistics:
  Analyzed Sentences: 100

  Error Rate (1 - similarity):
    Mean: 0.1234      ← Average 12.34% difference from original
    Median: 0.1156
    Std Dev: 0.0456
    Range: [0.0234, 0.3456]

  Similarity Score:
    Mean: 0.8766      ← Average 87.66% similar to original
    Median: 0.8844
    Std Dev: 0.0456

  Word Count Variance:
    Mean: 1.23 words  ← Average difference of 1-2 words
    Median: 1.00 words
```

### Interpreting the Graphs

**Error Rate Graph** (`visualizations/translation_error_rate_TIMESTAMP.png`)
- X-axis: Sentence number (1-100)
- Y-axis: Error rate (0-1)
- Blue points: Individual sentence errors
- Red line: Mean error rate
- **Use this to**: Identify which sentences had high translation errors

**Comprehensive Analysis** (`visualizations/translation_comprehensive_TIMESTAMP.png`)
- 4 panels showing different metrics
- All with mean reference lines
- **Use this to**: See overall translation quality patterns

**Error Distribution** (`visualizations/translation_distribution_TIMESTAMP.png`)
- Histogram showing frequency of error rates
- Red line: Mean, Green line: Median
- **Use this to**: Understand overall translation consistency

### What the Results Mean

| Error Rate | Interpretation |
|------------|----------------|
| < 0.10 (10%) | Excellent - Very minor differences |
| 0.10 - 0.20 | Good - Some variation, meaning preserved |
| 0.20 - 0.30 | Acceptable - Noticeable differences |
| > 0.30 (30%) | Review needed - Significant changes |

**Typical Results:**
- Mean error rate: 10-20% (0.10-0.20)
- Mean similarity: 80-90% (0.80-0.90)
- Word variance: 1-2 words on average

This is expected since the text goes through 3 translations!

---

## Project Structure

```
AgentsChainOrchestration/
├── README.md                      # This file
├── PRD.md                         # Product Requirements Document
├── requirements.txt               # Python dependencies
├── .env.example                   # Example environment configuration
├── config.py                      # Configuration management
├── base_agent.py                  # Base agent abstract class
├── english_to_russian_agent.py    # Agent 1: English → Russian
├── russian_to_hebrew_agent.py     # Agent 2: Russian → Hebrew
├── hebrew_to_english_agent.py     # Agent 3: Hebrew → English
├── orchestrator.py                # LLM orchestrator
├── main.py                        # Interactive mode application
├── bulk_translation.py            # Bulk translation with error analysis
├── sentence_generator.py          # Random sentence generator
├── error_analysis.py              # Error calculation module
├── visualization.py               # Graph generation module
└── visualizations/                # PNG graphs saved here
    └── README.md                  # Visualization guide
```

## Features

### Error Handling
- Each agent handles translation errors independently
- Orchestrator tracks which step failed
- Clear error messages with context
- Partial results available even on failure

### Logging
- Comprehensive logging at INFO and DEBUG levels
- Timestamps for all operations
- Duration tracking for each translation
- Input/output logging for debugging

### Metadata Tracking
Each translation includes:
- Agent name
- Source and target languages
- Input and output text
- Timestamp
- Duration
- Success/failure status
- Error messages (if any)

## Configuration Options

### API Key
Set via environment variable or .env file (see Installation section).

### LLM Model
By default, all agents use `gpt-4o-mini`. To change the model, edit the agent files:

```python
# In each agent file (e.g., english_to_russian_agent.py)
self.model = "gpt-4"  # Change to your preferred model
```

### Temperature
Translation temperature is set to 0.3 for consistency. To adjust:

```python
# In each agent's translate() method
temperature=0.5,  # Increase for more creative translations
```

## Testing

### Manual Testing
Use interactive mode to test different inputs:

```bash
python main.py
```

### Test Cases
Try various inputs:
- Simple sentences: "Hello world"
- Complex sentences: "The quick brown fox jumps over the lazy dog"
- Questions: "What is your name?"
- Longer text: Multiple sentences

## Troubleshooting

### "OpenAI API key not found"
- Ensure OPENAI_API_KEY is set in environment or .env file
- Verify there are no extra spaces in the API key
- Check that .env file is in the same directory as the code

### "Translation failed"
- Check your internet connection
- Verify your API key is valid and has credits
- Check OpenAI API status: https://status.openai.com/

### "Module not found"
- Ensure you've installed dependencies: `pip install -r requirements.txt`
- Verify you're in the correct directory
- Check that virtual environment is activated (if using one)

## Future Enhancements

Potential improvements (see PRD.md for details):
- [ ] Add more language translation agents
- [ ] Implement parallel agent execution capabilities
- [ ] Add caching for repeated translations
- [ ] Create web interface
- [ ] Add translation quality scoring
- [ ] Implement dynamic chain configuration
- [ ] Add performance monitoring dashboard

## API Costs

This system uses OpenAI's **gpt-4o-mini** model for all translations.

### Pricing (as of 2025)
- **Input tokens:** $0.150 per 1M tokens
- **Output tokens:** $0.600 per 1M tokens

### Cost Breakdown

Each sentence goes through **3 agents** (English → Russian → Hebrew → English), requiring **3 API calls**.

**Estimated token usage per API call:**
- Input: ~100 tokens (system prompt + sentence)
- Output: ~30 tokens (translation)
- **Cost per call:** ~$0.000033

### Cost and Time Estimates

| Scenario | Sentences | API Calls | Estimated Cost | Execution Time |
|----------|-----------|-----------|----------------|----------------|
| Single translation | 1 | 3 | $0.0001 | 3-4 seconds |
| Small batch | 40 | 120 | $0.004 (< 1¢) | 1.5-2 minutes |
| Full batch | 100 | 300 | $0.010 (1¢) | 4-5 minutes |

**Note:** Actual costs may vary based on sentence length and complexity. Longer sentences use more tokens.

### Cost Examples by Sentence Length

| Sentence Length | Tokens/Call | Cost/Sentence (3 calls) |
|-----------------|-------------|-------------------------|
| Short (5-10 words) | ~80 input, ~20 output | $0.00008 |
| Medium (10-20 words) | ~100 input, ~30 output | $0.0001 |
| Long (20-30 words) | ~130 input, ~50 output | $0.00015 |

### Monitor Your Usage
- **Usage dashboard:** https://platform.openai.com/usage
- **Billing settings:** https://platform.openai.com/settings/organization/billing

**Tip:** Start with small batches (40 sentences) to test costs before running larger batches.

## License

This project is for educational purposes.

## Support

For issues or questions:
1. Check the Troubleshooting section
2. Review the PRD.md for requirements and design
3. Check OpenAI API documentation: https://platform.openai.com/docs

## Example Output

```
╔═══════════════════════════════════════════════════════════════╗
║     Agents Chain Orchestration - Translation System          ║
║     English → Russian → Hebrew → English                      ║
╚═══════════════════════════════════════════════════════════════╝

✓ Configuration validated
Initializing translation orchestrator...
✓ Orchestrator initialized successfully

Interactive Mode - Enter text to translate through the chain
Commands:
  - Type 'quit' or 'exit' to exit
  - Type 'info' to see chain information
  - Enter any English text to start translation

Enter English text (or command): Good morning!

Executing translation chain...

================================================================================
Starting Translation Chain Execution
================================================================================
Input text: Good morning!
--------------------------------------------------------------------------------
Step 1/3: EnglishToRussian (English → Russian)
Input: Good morning!
Output: Доброе утро!
Duration: 0.89s
--------------------------------------------------------------------------------
Step 2/3: RussianToHebrew (Russian → Hebrew)
Input: Доброе утро!
Output: בוקר טוב!
Duration: 0.92s
--------------------------------------------------------------------------------
Step 3/3: HebrewToEnglish (Hebrew → English)
Input: בוקר טוב!
Output: Good morning!
Duration: 0.85s
--------------------------------------------------------------------------------
Translation Chain Completed Successfully!
Final output: Good morning!
================================================================================
Total execution time: 2.66s
================================================================================
```

## Contributing

This is an educational project. Feel free to:
- Experiment with different translation chains
- Add new agents for other languages
- Improve error handling
- Enhance logging and monitoring

---

**Built with:** Python, OpenAI API, LLM-based agents
**Purpose:** Demonstrating agent chaining and orchestration patterns
