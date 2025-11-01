# Project Design Document
## Agents Chain Orchestration System

---

## Table of Contents
1. [System Overview](#system-overview)
2. [Architecture Diagram](#architecture-diagram)
3. [Component Responsibilities](#component-responsibilities)
4. [Data Flow](#data-flow)
5. [Execution Flow](#execution-flow)
6. [Interaction Diagrams](#interaction-diagrams)
7. [Error Analysis Pipeline](#error-analysis-pipeline)

---

## System Overview

The Agents Chain Orchestration System is a multi-agent translation pipeline that demonstrates:
- **Agent Chaining**: Sequential execution of specialized agents
- **Orchestration**: Central coordinator managing workflow
- **Error Analysis**: Quality assessment of translation chains
- **Visualization**: Graphical representation of results

**Translation Chain**: English → Russian → Hebrew → English

**Purpose**: Demonstrate how information degrades/transforms through multiple AI agent translations and measure the variance.

---

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────┐
│                              USER INTERFACE                              │
│  ┌──────────────────────┐              ┌──────────────────────────┐    │
│  │   main.py            │              │  bulk_translation.py      │    │
│  │  (Interactive Mode)  │              │  (Batch Processing)       │    │
│  └──────────┬───────────┘              └───────────┬──────────────┘    │
└─────────────┼──────────────────────────────────────┼───────────────────┘
              │                                       │
              └───────────────┬───────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                         ORCHESTRATION LAYER                              │
│  ┌───────────────────────────────────────────────────────────────┐     │
│  │                   orchestrator.py                              │     │
│  │  • Manages agent registry                                      │     │
│  │  • Controls execution flow                                     │     │
│  │  • Handles errors and retries                                  │     │
│  │  • Collects results and metadata                               │     │
│  └─────────────────┬──────────────┬──────────────┬────────────────┘     │
└───────────────────┼──────────────┼──────────────┼──────────────────────┘
                    │              │              │
                    ▼              ▼              ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                            AGENT LAYER                                   │
│  ┌──────────────┐     ┌──────────────┐     ┌──────────────┐           │
│  │   Agent 1    │     │   Agent 2    │     │   Agent 3    │           │
│  │              │     │              │     │              │           │
│  │  English →   │ ──► │  Russian →   │ ──► │  Hebrew →    │           │
│  │  Russian     │     │  Hebrew      │     │  English     │           │
│  │              │     │              │     │              │           │
│  └──────┬───────┘     └──────┬───────┘     └──────┬───────┘           │
│         │                    │                    │                    │
│         └────────────────────┴────────────────────┘                    │
│                              │                                          │
│                   (All inherit from base_agent.py)                      │
└──────────────────────────────┼──────────────────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                        EXTERNAL SERVICES                                 │
│  ┌───────────────────────────────────────────────────────────────┐     │
│  │                    OpenAI API (GPT-4o-mini)                    │     │
│  │  • Performs actual translations                                │     │
│  │  • Called by each agent                                        │     │
│  └───────────────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────────────────┘

                               │
                               ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                       ANALYSIS & VISUALIZATION                           │
│  ┌─────────────────────┐            ┌──────────────────────┐           │
│  │  error_analysis.py  │            │  visualization.py    │           │
│  │  • Calculate errors │            │  • Generate graphs   │           │
│  │  • Compute metrics  │            │  • Create charts     │           │
│  │  • Statistics       │            │  • Export PNGs       │           │
│  └─────────────────────┘            └──────────────────────┘           │
└─────────────────────────────────────────────────────────────────────────┘

                               │
                               ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                            OUTPUT LAYER                                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────────┐     │
│  │ JSON Files   │  │  CSV Files   │  │  PNG Graphs              │     │
│  │ (Complete    │  │ (Tables &    │  │  (visualizations/)       │     │
│  │  data)       │  │  metrics)    │  │  • Error rate graph      │     │
│  │              │  │              │  │  • Comprehensive         │     │
│  │              │  │              │  │  • Distribution          │     │
│  └──────────────┘  └──────────────┘  └──────────────────────────┘     │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Component Responsibilities

### 1. User Interface Layer

#### **main.py** (Interactive Mode)
**Responsibilities:**
- Provide interactive command-line interface
- Accept single sentence input from user
- Display translation results with all intermediate steps
- Show chain information on request
- Handle user commands (info, quit, exit)

**Key Functions:**
- `run_interactive_mode()` - Main interaction loop
- `run_single_translation()` - Process one sentence
- `print_banner()` - Display welcome message

**Input**: User-entered English text
**Output**: Formatted translation summary with all steps

---

#### **bulk_translation.py** (Batch Processing)
**Responsibilities:**
- Generate multiple test sentences
- Process large batches through translation chain
- Coordinate error analysis
- Trigger visualization generation
- Save all results to files
- Display progress and statistics

**Key Functions:**
- `BulkTranslationProcessor.process_sentences()` - Process batch
- `BulkTranslationProcessor.get_statistics()` - Calculate stats
- `BulkTranslationProcessor.save_results()` - Export JSON
- `BulkTranslationProcessor.save_csv_summary()` - Export CSV

**Input**: Configuration (sentence count, word range)
**Output**: 6 files (3 CSV, 3 PNG)

---

### 2. Orchestration Layer

#### **orchestrator.py** (TranslationOrchestrator)
**Responsibilities:**
- Manage agent registry and lifecycle
- Define and enforce translation chain order
- Execute agents sequentially
- Pass output from one agent as input to next
- Collect metadata (duration, timestamps, status)
- Handle errors at any step in the chain
- Generate execution summaries
- Track overall success/failure

**Key Methods:**
```python
__init__(api_key)                    # Initialize all agents
execute_chain(input_text)            # Run full translation chain
get_translation_summary(results)     # Format results for display
list_agents()                        # Get registered agents
get_chain_info()                     # Get chain configuration
```

**Chain Definition:**
```python
self.chain = [
    "english_to_russian",   # Step 1
    "russian_to_hebrew",    # Step 2
    "hebrew_to_english"     # Step 3
]
```

**Orchestration Logic:**
1. Receive input text
2. For each agent in chain:
   - Call agent.process(current_text)
   - Check success/failure
   - If success: use output as next input
   - If failure: stop chain, report error
3. Return complete results with all steps

**Input**: English text + API key
**Output**: Dictionary with all translation steps and metadata

---

### 3. Agent Layer

#### **base_agent.py** (BaseAgent - Abstract Class)
**Responsibilities:**
- Define common agent interface
- Provide error handling framework
- Implement metadata tracking
- Validate input
- Log operations
- Format results consistently

**Key Methods:**
```python
__init__(name, source_lang, target_lang)  # Initialize agent
translate(text) [ABSTRACT]                # Must be implemented
process(text)                             # Main execution with error handling
```

**Process Flow:**
```
Input Text
    ↓
Validate Input (non-empty, string type)
    ↓
Start Timer
    ↓
Call translate() [implemented by subclass]
    ↓
Stop Timer
    ↓
Package Result (success, text, duration, metadata)
    ↓
Return Result Dictionary
```

**Result Dictionary Structure:**
```python
{
    "success": bool,
    "agent_name": str,
    "source_language": str,
    "target_language": str,
    "input_text": str,
    "translated_text": str,
    "timestamp": str (ISO format),
    "duration_seconds": float,
    "error": str or None
}
```

---

#### **english_to_russian_agent.py** (EnglishToRussianAgent)
**Responsibilities:**
- Translate English text to Russian
- Use OpenAI API for translation
- Preserve meaning and tone
- Handle API errors
- Return Russian text

**Translation Prompt:**
```
System: "You are a professional translator specializing in
         English to Russian translation. Translate accurately
         and naturally. Return ONLY the translation."

User: "Translate the following English text to Russian: [TEXT]"
```

**Input**: English text
**Output**: Russian text

---

#### **russian_to_hebrew_agent.py** (RussianToHebrewAgent)
**Responsibilities:**
- Translate Russian text to Hebrew
- Use OpenAI API for translation
- Preserve meaning and tone
- Handle API errors
- Return Hebrew text

**Translation Prompt:**
```
System: "You are a professional translator specializing in
         Russian to Hebrew translation. Translate accurately
         and naturally. Return ONLY the translation."

User: "Translate the following Russian text to Hebrew: [TEXT]"
```

**Input**: Russian text
**Output**: Hebrew text

---

#### **hebrew_to_english_agent.py** (HebrewToEnglishAgent)
**Responsibilities:**
- Translate Hebrew text to English
- Use OpenAI API for translation
- Preserve meaning and tone
- Handle API errors
- Return English text

**Translation Prompt:**
```
System: "You are a professional translator specializing in
         Hebrew to English translation. Translate accurately
         and naturally. Return ONLY the translation."

User: "Translate the following Hebrew text to English: [TEXT]"
```

**Input**: Hebrew text
**Output**: English text

---

### 4. Support Components

#### **sentence_generator.py** (SentenceGenerator)
**Responsibilities:**
- Generate random grammatically correct English sentences
- Control sentence length (10-20 words)
- Provide variety in sentence structure
- Create realistic test data

**Word Banks:**
- Subjects: 20 options (The cat, A dog, The student, etc.)
- Verbs: 24 options (walks, runs, studies, etc.)
- Objects: 20 options (in the park, at the office, etc.)
- Time phrases: 20 options (every morning, on weekends, etc.)
- Descriptors: 20 options (carefully, quickly, etc.)
- Additional clauses: 20 options (to improve skills, etc.)

**Generation Algorithm:**
```
1. Select random: subject + verb + object
2. Optionally add: descriptor (50% chance)
3. Optionally add: time phrase (70% chance)
4. If word count < min: add clause
5. Ensure word count: 10-20 words
6. Add period
7. Return sentence
```

**Input**: Count, min_words, max_words
**Output**: List of generated sentences

---

#### **config.py** (Config)
**Responsibilities:**
- Load configuration from environment
- Manage API keys securely
- Validate configuration
- Provide configuration access to other components

**Configuration Items:**
- OpenAI API Key (from environment variable)

**Input**: Environment variables
**Output**: Configuration object

---

### 5. Analysis Layer

#### **error_analysis.py** (TranslationErrorAnalyzer)
**Responsibilities:**
- Compare original and final English text
- Calculate similarity scores
- Compute error rates
- Measure word count variance
- Calculate edit distance (Levenshtein)
- Generate statistical summaries
- Normalize text for fair comparison

**Metrics Calculated:**

1. **Similarity Score** (0.0 - 1.0)
   - Uses Python's SequenceMatcher
   - Compares normalized texts
   - Higher = more similar

2. **Error Rate** (0.0 - 1.0)
   - Formula: 1 - Similarity
   - Lower = better quality

3. **Word Count Variance**
   - Absolute difference in word count
   - Shows if words added/removed

4. **Edit Distance**
   - Levenshtein distance (character-level)
   - Minimum edits to transform input → output
   - Counts: insertions, deletions, substitutions

5. **Normalized Edit Distance** (0.0 - 1.0)
   - Edit distance / max(len(text1), len(text2))
   - Allows fair comparison across lengths

**Text Normalization:**
```
1. Convert to lowercase
2. Remove extra whitespace
3. Strip trailing punctuation
4. Return normalized text
```

**Statistical Analysis:**
- Mean, Median, Standard Deviation
- Min, Max values
- Per-metric summaries

**Input**: List of translation results
**Output**: List of analysis dictionaries + statistics

---

#### **visualization.py** (TranslationVisualizer)
**Responsibilities:**
- Generate professional graphs (300 DPI)
- Create three types of visualizations
- Save to visualizations/ folder
- Apply consistent styling
- Add mean/median reference lines
- Create readable, publication-quality charts

**Graph Types:**

1. **Error Rate Graph** (main graph)
   - Line plot with scatter points
   - X-axis: Sentence number (1-100)
   - Y-axis: Error rate (0-1)
   - Red dashed line: mean error
   - Purpose: Identify problematic sentences

2. **Comprehensive Analysis** (4-panel)
   - Panel 1: Error rate per sentence
   - Panel 2: Similarity score per sentence
   - Panel 3: Word count variance (bar chart)
   - Panel 4: Normalized edit distance
   - Purpose: Overall quality assessment

3. **Error Distribution** (histogram)
   - 20 bins
   - Red line: mean
   - Green line: median
   - Purpose: Understand consistency

**Styling:**
- Style: seaborn-darkgrid
- DPI: 300 (high resolution)
- Format: PNG
- Colors: Blue (data), Red (mean), Green (median)

**Input**: List of analysis results
**Output**: 3 PNG files in visualizations/ folder

---

## Data Flow

### Complete Data Flow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│ STEP 1: INPUT GENERATION                                        │
└─────────────────────────────────────────────────────────────────┘
                              │
                    sentence_generator.py
                              │
                              ▼
                  ┌────────────────────────┐
                  │  100 English Sentences │
                  │  (10-20 words each)    │
                  └────────────┬───────────┘
                              │
┌─────────────────────────────────────────────────────────────────┐
│ STEP 2: TRANSLATION CHAIN (for each sentence)                  │
└─────────────────────────────────────────────────────────────────┘
                              │
                     orchestrator.py
                              │
                              ▼
        ┌─────────────────────────────────────────────┐
        │ Sentence #1: "Hello, how are you?"         │
        └─────────────┬───────────────────────────────┘
                      │
                      ├─► Agent 1: english_to_russian_agent.py
                      │   Input:  "Hello, how are you?"
                      │   ↓ OpenAI API Call
                      │   Output: "Здравствуйте, как дела?"
                      │
                      ├─► Agent 2: russian_to_hebrew_agent.py
                      │   Input:  "Здравствуйте, как дела?"
                      │   ↓ OpenAI API Call
                      │   Output: "שלום, מה שלומך?"
                      │
                      └─► Agent 3: hebrew_to_english_agent.py
                          Input:  "שלום, מה שלומך?"
                          ↓ OpenAI API Call
                          Output: "Hello, how are you?"
                              │
                              ▼
        ┌─────────────────────────────────────────────┐
        │ Result Dictionary:                          │
        │ {                                            │
        │   "success": true,                          │
        │   "input_text": "Hello, how are you?",     │
        │   "final_output": "Hello, how are you?",   │
        │   "translations": [...]                     │
        │   "duration": 2.45                          │
        │ }                                            │
        └─────────────┬───────────────────────────────┘
                      │
                (Repeat for all 100 sentences)
                      │
                      ▼
        ┌─────────────────────────────────────────────┐
        │ List of 100 Result Dictionaries             │
        └─────────────┬───────────────────────────────┘
                      │
┌─────────────────────────────────────────────────────────────────┐
│ STEP 3: ERROR ANALYSIS                                          │
└─────────────────────────────────────────────────────────────────┘
                      │
               error_analysis.py
                      │
                      ▼
        For each result:
          Compare: input_text vs final_output
          Calculate:
            - Similarity: 0.87
            - Error Rate: 0.13
            - Word Variance: 0
            - Edit Distance: 0
                      │
                      ▼
        ┌─────────────────────────────────────────────┐
        │ Analysis Results + Statistics               │
        │ {                                            │
        │   "sentence_number": 1,                     │
        │   "original": "Hello, how are you?",        │
        │   "final": "Hello, how are you?",           │
        │   "similarity": 1.0,                        │
        │   "error_rate": 0.0,                        │
        │   "word_count_variance": 0,                 │
        │   ...                                        │
        │ }                                            │
        └─────────────┬───────────────────────────────┘
                      │
┌─────────────────────────────────────────────────────────────────┐
│ STEP 4: VISUALIZATION                                           │
└─────────────────────────────────────────────────────────────────┘
                      │
               visualization.py
                      │
                      ├─► Create error rate graph
                      │   (Y: error, X: sentence #)
                      │
                      ├─► Create comprehensive analysis
                      │   (4 panels)
                      │
                      └─► Create error distribution
                          (histogram)
                      │
                      ▼
        ┌─────────────────────────────────────────────┐
        │ 3 PNG files in visualizations/              │
        └─────────────┬───────────────────────────────┘
                      │
┌─────────────────────────────────────────────────────────────────┐
│ STEP 5: OUTPUT                                                  │
└─────────────────────────────────────────────────────────────────┘
                      │
           bulk_translation.py
                      │
                      ├─► Save JSON: translation_results_*.json
                      │   (complete data)
                      │
                      ├─► Save CSV: translation_summary_*.csv
                      │   (translation table)
                      │
                      └─► Save CSV: error_analysis_*.csv
                          (metrics table)
                      │
                      ▼
        ┌─────────────────────────────────────────────┐
        │ 6 OUTPUT FILES                               │
        │ • 3 CSV files (main directory)              │
        │ • 3 PNG files (visualizations/ folder)      │
        └─────────────────────────────────────────────┘
```

---

## Execution Flow

### Sequence Diagram: Single Sentence Translation

```
User          main.py      orchestrator.py    Agent1      Agent2      Agent3      OpenAI API
 │                │               │              │           │           │              │
 │  Enter text    │               │              │           │           │              │
 │ ──────────────►│               │              │           │           │              │
 │                │  execute_     │              │           │           │              │
 │                │  chain()      │              │           │           │              │
 │                │ ─────────────►│              │           │           │              │
 │                │               │              │           │           │              │
 │                │               │  process()   │           │           │              │
 │                │               │ ────────────►│           │           │              │
 │                │               │              │           │           │              │
 │                │               │              │ translate()          │              │
 │                │               │              │ ─────────────────────────────────────►│
 │                │               │              │           │           │   API Call   │
 │                │               │              │◄──────────────────────────────────────│
 │                │               │              │    Russian text      │              │
 │                │               │◄─────────────│           │           │              │
 │                │               │   Result     │           │           │              │
 │                │               │              │           │           │              │
 │                │               │  process()   │           │           │              │
 │                │               │ ─────────────────────────►           │              │
 │                │               │              │           │           │              │
 │                │               │              │  translate()          │              │
 │                │               │              │           │ ──────────────────────────►│
 │                │               │              │           │           │   API Call   │
 │                │               │              │           │◄───────────────────────────│
 │                │               │              │           │  Hebrew text              │
 │                │               │◄──────────────────────────           │              │
 │                │               │   Result     │           │           │              │
 │                │               │              │           │           │              │
 │                │               │  process()   │           │           │              │
 │                │               │ ────────────────────────────────────►│              │
 │                │               │              │           │           │              │
 │                │               │              │           │  translate()             │
 │                │               │              │           │           │ ─────────────►│
 │                │               │              │           │           │   API Call   │
 │                │               │              │           │           │◄──────────────│
 │                │               │              │           │           │ English text │
 │                │               │◄─────────────────────────────────────│              │
 │                │               │   Result     │           │           │              │
 │                │               │              │           │           │              │
 │                │◄──────────────│              │           │           │              │
 │                │  Full Results │              │           │           │              │
 │                │               │              │           │           │              │
 │◄───────────────│              │              │           │           │              │
 │  Display       │               │              │           │           │              │
 │  Summary       │               │              │           │           │              │
```

### Bulk Translation Execution Flow

```
START
  │
  ├─► Initialize
  │   • Load configuration (API key)
  │   • Create orchestrator
  │   • Initialize all 3 agents
  │
  ├─► Generate Sentences
  │   • sentence_generator.py
  │   • Create 100 sentences (10-20 words)
  │
  ├─► Process Translations (Loop: 100 times)
  │   │
  │   For each sentence:
  │   │
  │   ├─► orchestrator.execute_chain(sentence)
  │   │   │
  │   │   ├─► Agent 1: English → Russian
  │   │   │   • Call OpenAI API
  │   │   │   • Return Russian text
  │   │   │
  │   │   ├─► Agent 2: Russian → Hebrew
  │   │   │   • Call OpenAI API
  │   │   │   • Return Hebrew text
  │   │   │
  │   │   └─► Agent 3: Hebrew → English
  │   │       • Call OpenAI API
  │   │       • Return English text
  │   │
  │   ├─► Collect result
  │   ├─► Display progress
  │   └─► Continue to next sentence
  │
  ├─► Analyze Errors
  │   • error_analysis.py
  │   • For each result:
  │     - Compare original vs final
  │     - Calculate metrics
  │     - Compute statistics
  │
  ├─► Generate Visualizations
  │   • visualization.py
  │   • Create 3 PNG graphs
  │   • Save to visualizations/
  │
  ├─► Save Results
  │   • JSON: Complete data
  │   • CSV: Translation summary
  │   • CSV: Error analysis
  │
  └─► Display Summary
      • Statistics
      • Error metrics
      • File locations
END
```

---

## Error Analysis Pipeline

### Error Analysis Data Flow

```
┌─────────────────────────────────────────────────────────────────┐
│ INPUT: Translation Results                                      │
│ [                                                                │
│   {                                                              │
│     "sentence_number": 1,                                       │
│     "input_text": "The cat walks in the park",                 │
│     "final_output": "The cat walks through the park",          │
│     "success": true                                             │
│   },                                                             │
│   ...                                                            │
│ ]                                                                │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 1: Text Normalization (for each result)                   │
│                                                                  │
│ Original: "The cat walks in the park."                         │
│ Final:    "The cat walks through the park."                    │
│                                                                  │
│ Normalize:                                                       │
│ • Convert to lowercase                                          │
│ • Remove extra whitespace                                       │
│ • Strip trailing punctuation                                   │
│                                                                  │
│ Normalized Original: "the cat walks in the park"               │
│ Normalized Final:    "the cat walks through the park"          │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 2: Metric Calculation                                     │
│                                                                  │
│ 1. Similarity Score (SequenceMatcher)                          │
│    Compare: "the cat walks in the park"                        │
│         vs: "the cat walks through the park"                   │
│    Result: 0.85 (85% similar)                                  │
│                                                                  │
│ 2. Error Rate                                                   │
│    Formula: 1 - similarity                                      │
│    Result: 0.15 (15% error)                                    │
│                                                                  │
│ 3. Word Count Variance                                          │
│    Original: 6 words                                            │
│    Final: 6 words                                               │
│    Variance: |6 - 6| = 0                                       │
│                                                                  │
│ 4. Edit Distance (Levenshtein)                                 │
│    Minimum edits to transform:                                  │
│    "in" → "through"                                             │
│    Distance: 5 character edits                                 │
│                                                                  │
│ 5. Normalized Edit Distance                                     │
│    Formula: distance / max(len1, len2)                         │
│    Result: 5 / 32 = 0.156                                      │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 3: Analysis Result                                        │
│ {                                                                │
│   "sentence_number": 1,                                         │
│   "original": "The cat walks in the park.",                    │
│   "final": "The cat walks through the park.",                  │
│   "similarity": 0.85,                                           │
│   "error_rate": 0.15,                                           │
│   "word_count_variance": 0,                                     │
│   "edit_distance": 5,                                           │
│   "normalized_edit_distance": 0.156,                            │
│   "original_word_count": 6,                                     │
│   "final_word_count": 6                                         │
│ }                                                                │
└────────────────────────┬────────────────────────────────────────┘
                         │
                    (Repeat for all 100)
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│ STEP 4: Statistical Summary                                    │
│                                                                  │
│ Error Rate Statistics:                                          │
│   Mean:   0.1234                                                │
│   Median: 0.1156                                                │
│   Std:    0.0456                                                │
│   Min:    0.0234                                                │
│   Max:    0.3456                                                │
│                                                                  │
│ Similarity Statistics:                                          │
│   Mean:   0.8766                                                │
│   Median: 0.8844                                                │
│   Std:    0.0456                                                │
│                                                                  │
│ Word Variance Statistics:                                       │
│   Mean:   1.23 words                                            │
│   Median: 1.00 words                                            │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│ OUTPUT: Analysis Results + Statistics                          │
│ • Used by visualization.py for graphs                          │
│ • Saved to error_analysis_*.csv                                │
│ • Displayed in console summary                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## Component Dependencies

```
                      config.py
                          │
                          │ (API key)
                          │
            ┌─────────────┴─────────────┐
            │                           │
            ▼                           ▼
    orchestrator.py              visualization.py
            │                           │
            │ (creates)                 │ (creates)
            │                           │
            ▼                           ▼
    ┌──────────────┐          visualizations/
    │  Agent Layer │               (folder)
    │              │
    │ • base_agent.py (parent)
    │ • english_to_russian_agent.py
    │ • russian_to_hebrew_agent.py
    │ • hebrew_to_english_agent.py
    └──────────────┘
            │
            │ (uses)
            │
            ▼
      OpenAI API


    sentence_generator.py ──► bulk_translation.py ──► orchestrator.py
                                      │
                                      ├──► error_analysis.py
                                      │
                                      └──► visualization.py
```

---

## Summary

### Key Design Principles

1. **Separation of Concerns**
   - Each component has a single, well-defined responsibility
   - Agents only translate, orchestrator only manages, analyzer only analyzes

2. **Modular Architecture**
   - Components are independent and reusable
   - Easy to add new agents or modify existing ones
   - Can swap out analysis or visualization modules

3. **Sequential Processing**
   - Agents execute in strict order
   - Output of one agent is input to next
   - Clear data flow through the system

4. **Comprehensive Error Handling**
   - Each layer handles its own errors
   - Errors propagate up with context
   - Partial results saved even on failure

5. **Rich Metadata**
   - Every operation tracked with timestamps
   - Durations measured at each step
   - Complete audit trail of execution

6. **Multiple Output Formats**
   - JSON for complete data
   - CSV for analysis in spreadsheets
   - PNG for visual presentation
   - Console for immediate feedback

### System Characteristics

- **Scalable**: Easy to add more agents to chain
- **Observable**: Comprehensive logging and metrics
- **Testable**: Each component can be tested independently
- **Maintainable**: Clear responsibilities and interfaces
- **Extensible**: New analysis metrics can be added easily
- **User-Friendly**: Multiple interfaces (interactive, batch)

---

**End of Project Design Document**
