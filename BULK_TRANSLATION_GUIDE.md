# Bulk Translation Program Guide

## Overview

This program automatically generates 100 English sentences (10-20 words each) and translates them through the complete agent chain:
**English → Russian → Hebrew → English**

## How to Run

Simply execute:
```bash
python bulk_translation.py
```

## What It Does

1. **Generates 100 sentences**: Creates random but grammatically correct English sentences
2. **Translates each sentence**: Processes through all 3 agents in sequence
3. **Tracks progress**: Shows real-time progress for each sentence
4. **Calculates statistics**: Computes success rates, durations, and agent performance
5. **Saves results**: Exports data to JSON and CSV files

## Output

### Console Output
During execution, you'll see:
- Progress for each sentence (1/100, 2/100, etc.)
- Original and final translations
- Success/failure status
- Summary statistics at the end

### Generated Files

1. **JSON File** (`translation_results_TIMESTAMP.json`)
   - Complete detailed results
   - All intermediate translations
   - Metadata and statistics
   - Timestamps and durations

2. **CSV File** (`translation_summary_TIMESTAMP.csv`)
   - Spreadsheet-compatible format
   - Columns: Sentence #, Status, Original, Russian, Hebrew, Final, Duration, Error
   - Easy to analyze in Excel or Google Sheets

## Example Output

```
================================================================================
BULK TRANSLATION PROGRAM
Generating 100 sentences and translating through agent chain
================================================================================
✓ Configuration validated
Initializing translation orchestrator...
✓ Orchestrator initialized

Generating 100 sentences (10-20 words each)...
✓ Generated 100 sentences

Example sentences:
  1. The cat walks carefully in the park every morning because it brings joy. (13 words)
  2. A dog runs quickly at the beach on weekends to achieve their goals. (14 words)
  3. The student studies diligently in the library during the week for personal growth. (13 words)
  ... and 97 more

Processing 100 sentences through the translation chain...
================================================================================

[1/100] Processing: The cat walks carefully in the park every morning because it brings joy.
  ✓ Success - Final: The cat walks carefully in the park every morning because it brings joy.

[2/100] Processing: A dog runs quickly at the beach on weekends to achieve their goals.
  ✓ Success - Final: A dog runs quickly at the beach on weekends to achieve their goals.

...

================================================================================
BULK TRANSLATION SUMMARY
================================================================================

Overall Statistics:
  Total Sentences: 100
  Successful: 100 (100.0%)
  Failed: 0
  Total Duration: 245.67 seconds
  Average Duration per Sentence: 2.46 seconds

Agent Performance:
  EnglishToRussian:
    Processed: 100 sentences
    Avg Duration: 0.82s
  RussianToHebrew:
    Processed: 100 sentences
    Avg Duration: 0.81s
  HebrewToEnglish:
    Processed: 100 sentences
    Avg Duration: 0.83s

================================================================================

Saving results...
✓ Results saved to: translation_results_20251030_173000.json
✓ CSV summary saved to: translation_summary_20251030_173000.csv

✓ Bulk translation complete!
```

## Understanding Results

### Success Rate
Shows what percentage of sentences translated successfully through the full chain.

### Agent Performance
Shows average translation time for each agent, helping identify bottlenecks.

### CSV Analysis
Open the CSV file in Excel/Google Sheets to:
- Compare original vs final translations
- See how meaning is preserved through the chain
- Identify patterns in translation differences
- Calculate additional statistics

## Interrupting the Process

If you need to stop the program:
- Press `Ctrl+C`
- Partial results will be saved automatically
- You'll get statistics for completed translations

## API Usage Note

This program makes **300 API calls** (100 sentences × 3 agents each).

Approximate cost with gpt-4o-mini:
- Very low cost per sentence
- Monitor your usage at: https://platform.openai.com/usage

## Customization

To change the number of sentences or word count, edit `bulk_translation.py`:

```python
# Change sentence count
sentences = generator.generate_sentences(count=50, min_words=10, max_words=20)

# Change word range
sentences = generator.generate_sentences(count=100, min_words=5, max_words=15)
```

## Troubleshooting

**"OpenAI API key not found"**
- Set environment variable: `export OPENAI_API_KEY='your-key'`

**Rate limit errors**
- OpenAI has rate limits
- The program will show which sentence failed
- You can re-run for just the failed sentences

**Takes too long**
- Expected: ~2-3 seconds per sentence
- Total time: ~4-5 minutes for 100 sentences
- Be patient, each sentence requires 3 API calls

## What to Do with Results

1. **Analyze translation quality**: Compare original vs final English
2. **Study language patterns**: Look at intermediate translations
3. **Performance optimization**: Check which agent is slowest
4. **Quality metrics**: Calculate similarity between input and output
5. **Report generation**: Use CSV data for presentations

---

**Estimated Runtime**: 4-5 minutes for 100 sentences
**API Calls**: 300 (100 sentences × 3 agents)
**Output**: 2 files (JSON + CSV)
