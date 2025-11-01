# Quick Reference Guide

## Installation & Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Set API key
export OPENAI_API_KEY='your-key-here'
```

## Run Programs

### Bulk Translation with Error Analysis (Main Program)
```bash
python bulk_translation.py
```
- Generates 100 sentences
- Translates through chain
- Analyzes errors
- Creates 6 output files (3 CSV + 3 PNG graphs)
- Runtime: ~4-5 minutes

### Interactive Mode
```bash
python main.py
```
- Translate individual sentences
- See step-by-step results
- Interactive commands (info, quit)

## Output Files

| File | Description |
|------|-------------|
| `translation_results_*.json` | Complete translation data |
| `translation_summary_*.csv` | Translation summary table |
| `error_analysis_*.csv` | Error metrics per sentence |
| `translation_error_rate_*.png` | Error rate graph (main graph) |
| `translation_comprehensive_*.png` | 4-panel analysis |
| `translation_distribution_*.png` | Error histogram |

## Key Metrics

### Error Rate
- Range: 0.0 (perfect) to 1.0 (completely different)
- Formula: 1 - Similarity
- Lower is better

### Similarity Score
- Range: 0.0 to 1.0
- Measures text similarity
- Higher is better

### Word Count Variance
- Absolute difference in word count
- Shows if words are added/removed

## Graph Types

### 1. Error Rate Graph (Y: error, X: sentence #)
- **Primary visualization** requested
- Shows error for each sentence
- Red line = mean error rate
- Easy to spot problematic sentences

### 2. Comprehensive Analysis
- 4 panels in one image
- Error rate, similarity, word variance, edit distance
- Complete overview

### 3. Distribution Histogram
- Shows error frequency
- Normal distribution expected
- Outliers visible

## Typical Results

- **Error Rate**: 0.10 - 0.20 (10-20% difference)
- **Similarity**: 0.80 - 0.90 (80-90% match)
- **Word Variance**: 1-2 words
- **Success Rate**: 95-100%

## Troubleshooting

| Issue | Solution |
|-------|----------|
| API key error | Set OPENAI_API_KEY environment variable |
| Module not found | Run `pip install -r requirements.txt` |
| No graphs generated | Check if matplotlib installed correctly |
| High error rates | Normal for complex chain, review CSV |

## File Structure

```
AgentsChainOrchestration/
├── Core Agents
│   ├── base_agent.py
│   ├── english_to_russian_agent.py
│   ├── russian_to_hebrew_agent.py
│   └── hebrew_to_english_agent.py
├── Orchestration
│   └── orchestrator.py
├── Applications
│   ├── main.py (interactive)
│   └── bulk_translation.py (main program)
├── Analysis
│   ├── error_analysis.py
│   ├── visualization.py
│   └── sentence_generator.py
├── Config
│   ├── config.py
│   ├── .env.example
│   └── requirements.txt
└── Documentation
    ├── README.md (comprehensive)
    ├── PRD.md (requirements)
    ├── BULK_TRANSLATION_GUIDE.md
    ├── ERROR_ANALYSIS_GUIDE.md
    └── QUICK_REFERENCE.md (this file)
```

## Commands Summary

```bash
# Basic usage
python bulk_translation.py              # Run full analysis

# Interactive mode
python main.py                          # Single translations
python main.py "Your text here"         # One-off translation

# View examples
head -20 error_analysis_*.csv           # See first 20 results
open translation_error_rate_*.png       # View error graph
```

## Customization

### Change sentence count
Edit `bulk_translation.py` line 258:
```python
sentences = generator.generate_sentences(count=50, min_words=10, max_words=20)
```

### Change LLM model
Edit agent files (english_to_russian_agent.py, etc.):
```python
self.model = "gpt-4"  # Change from gpt-4o-mini
```

### Adjust graph style
Edit `visualization.py` line 14:
```python
plt.style.use('ggplot')  # Try different styles
```

## API Cost Estimate

- Model: gpt-4o-mini
- Per run: 300 API calls (100 sentences × 3 agents)
- Very low cost (~few cents per run)
- Monitor at: https://platform.openai.com/usage

## Documentation Guide

| Document | When to Read |
|----------|--------------|
| **QUICK_REFERENCE.md** | Quick lookups, commands |
| **README.md** | First time setup, full guide |
| **BULK_TRANSLATION_GUIDE.md** | Bulk program details |
| **ERROR_ANALYSIS_GUIDE.md** | Understanding metrics |
| **PRD.md** | System design, architecture |

## Support

1. Check error messages in console
2. Review relevant documentation
3. Verify API key is set correctly
4. Check OpenAI API status: https://status.openai.com/

---

**Quick Start**: `pip install -r requirements.txt && export OPENAI_API_KEY='key' && python bulk_translation.py`
