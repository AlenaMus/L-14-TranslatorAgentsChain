# Translation Chain Demo

This folder contains demo files, scripts, and results for the Translation Chain Orchestration system.

## Contents

```
demo/
├── README.md                    # This file
├── run_demo.py                  # Demo script to run sample translations
├── sample_inputs/               # Sample input files
│   └── sample_sentences.txt     # 10 sample sentences for testing
├── results/                     # Demo output results
│   ├── demo_error_analysis_*.csv
│   ├── demo_translation_results_*.json
│   ├── demo_translation_summary_*.csv
│   └── translation_chain_results.txt
└── visualizations/              # Demo visualization graphs
    ├── demo_comprehensive_*.png
    ├── demo_distribution_*.png
    └── demo_error_rate_*.png
```

## Quick Start

### 1. Run the Demo Script

```bash
# From the demo folder
python3 run_demo.py
```

**What it does:**
- Translates 5 sample sentences through the chain
- Shows real-time progress
- Saves results to `demo/results/`
- Displays summary statistics

**Expected output:**
```
Translation Demo
English → Russian → Hebrew → English

Input: The girl went to school on the rainy day
✓ Translation successful!
...
```

### 2. Run from Main Project

You can also run the main project scripts and they work independently:

```bash
# From the parent directory
cd ..

# Single translation
python3 main.py "Your sentence here"

# Bulk translation (40 sentences)
python3 bulk_translation.py
```

## Demo Files Explained

### Results Files

**`demo_translation_results_*.json`**
- Complete translation data in JSON format
- Contains all intermediate translations
- Includes metadata (timestamps, durations, errors)
- Use for programmatic analysis

**`demo_translation_summary_*.csv`**
- CSV table with all translations
- Columns: Sentence #, Status, Original, Russian, Hebrew, Final, Duration, Error
- Easy to open in Excel/Google Sheets
- Good for quick review

**`demo_error_analysis_*.csv`**
- Error metrics for each sentence
- Shows similarity scores, error rates, word variance
- Useful for quality assessment
- Columns: Sentence #, Original, Final, Error Rate, Similarity, Word Count Variance, Edit Distance

**`translation_chain_results.txt`**
- Human-readable formatted output
- Shows step-by-step translation process
- Includes comparison between original and final
- Good for presentations

### Visualization Files

**`demo_error_rate_*.png`**
- Graph showing error rate for each sentence
- X-axis: Sentence number
- Y-axis: Error rate (0-1)
- Red line shows mean error rate

**`demo_comprehensive_*.png`**
- 4-panel analysis showing:
  - Error rate over sentences
  - Similarity score over sentences
  - Word count variance
  - Edit distance
- Complete overview of translation quality

**`demo_distribution_*.png`**
- Histogram of error rate distribution
- Shows frequency of different error levels
- Red line: mean, Green line: median

## Sample Input Files

**`sample_sentences.txt`**
- Contains 10 pre-written sample sentences
- Range from simple to complex
- Use for testing without generating random sentences

## Understanding the Results

### Error Metrics

| Metric | Description | Range | Better Value |
|--------|-------------|-------|--------------|
| **Error Rate** | 1 - Similarity | 0.0 - 1.0 | Lower (closer to 0) |
| **Similarity Score** | Text similarity | 0.0 - 1.0 | Higher (closer to 1) |
| **Word Count Variance** | Difference in word count | 0 - N | Lower |
| **Edit Distance** | Character-level changes needed | 0 - N | Lower |

### Quality Interpretation

| Error Rate | Quality | Meaning |
|------------|---------|---------|
| < 0.10 (10%) | Excellent | Very minor differences |
| 0.10 - 0.20 | Good | Some variation, meaning preserved |
| 0.20 - 0.30 | Acceptable | Noticeable differences |
| > 0.30 (30%) | Review needed | Significant changes |

## Cost Estimate

Running the demo script (5 sentences):
- **API calls:** 15 (5 sentences × 3 agents)
- **Estimated cost:** < $0.001 (less than 0.1 cent)
- **Execution time:** 15-20 seconds

## Customizing the Demo

### Modify Demo Sentences

Edit `run_demo.py` line 111:

```python
demo_sentences = [
    "Your first sentence",
    "Your second sentence",
    # Add more sentences here
]
```

### Run with Custom Input File

Create a Python script to read from `sample_sentences.txt`:

```python
# From the demo folder
import sys
sys.path.insert(0, '..')

from orchestrator import TranslationOrchestrator
from config import config

orchestrator = TranslationOrchestrator(api_key=config.get_api_key())

with open('sample_inputs/sample_sentences.txt', 'r') as f:
    sentences = [line.strip() for line in f if line.strip()]

for sentence in sentences:
    result = orchestrator.execute_chain(sentence)
    print(f"{sentence} → {result['final_output']}")
```

## Troubleshooting

**"Configuration Error"**
- Make sure you're in the main project directory
- Ensure `.env` file exists in parent directory with `OPENAI_API_KEY`

**"Module not found"**
- Run from the demo folder: `python3 run_demo.py`
- Or add parent to path: `sys.path.insert(0, '..')`

**"API quota exceeded"**
- Check your OpenAI account has credits
- Visit: https://platform.openai.com/usage

## Next Steps

After reviewing the demo:

1. **Run your own sentences:** Modify `run_demo.py` with your text
2. **Bulk translation:** Run `python3 ../bulk_translation.py` for 40 sentences
3. **Analyze results:** Open CSV files in Excel or Python/Pandas
4. **View graphs:** Check visualization PNG files for error patterns

## Demo Results Summary

The included demo results show:
- **Translation quality:** Average error rate ~10-15%
- **Consistency:** Most sentences translate well
- **Pattern:** Simple sentences have lower error rates
- **Observation:** Articles ("the" vs "a") often change

---

**For more information, see the main project README.md in the parent directory.**
