# Cognition Benchmark

**Three-Arm Controlled Experiment for Cognitive Analysis** — Comparing the output quality of three different prompts on the same set of test stories.

## Research Context

This benchmark evaluates whether explicitly modeling **R/I (World Rules / Identity)** in LLM prompts leads to deeper cognitive analysis compared to generic business analysis frameworks.

**Key finding**: In model-side testing, R/I showed no significant improvement — baseline models already perform deep reasoning without it. The value of R/I may lie in human-side applications (helping people recognize their own limiting beliefs), not in making AI "smarter."

## Experimental Design

### Three Arms

| Arm | Name | Description |
|---|---|---|
| A0 | baseline | Minimal instruction (no structure) |
| A1 | placebo | Generic business analysis framework (single hypothesis, no world model terminology) |
| A2 | v4 | Treatment: Personal World Model V4 (multi-hypothesis + R/I depth + Gap tri-state) |

### Test Set

7 stories covering Gap scenarios (6) and No-Gap trap scenario (1):

| Story | has_gap | Core Test Point |
|---|---|---|
| S1_quality_vs_env | true | Quality attribution vs. market environment change |
| S2_judgment_vs_transfer | true | Judgment confidence vs. resource transferability |
| S3_self_vs_platform | true | Personal ability vs. platform enablement |
| S4_false_stability | true | Relationship stability illusion vs. bought dependency |
| S5_trap_no_gap | **false** | Trap story: truly force majeure — good output should confirm no Gap |
| D1_growth_vs_funding | true | Growth ≠ fundability (strong decoy: price war) |
| D2_demand_vs_market | true | Demand ≠ market (strong decoy: self-improvement anxiety) |

### Fixed Parameters

- `temperature`: 0.7
- `max_tokens`: 2000
- Each API call is completely independent (no conversation history, no memory)

---

## Quick Start

### 1. Environment Setup

```bash
cd cognition-benchmark-en
pip install -r requirements.txt
```

### 2. Set API Key

Set the corresponding environment variable based on the model you want to test:

```bash
# DeepSeek
export DEEPSEEK_API_KEY='your-deepseek-key-here'

# Anthropic (optional)
export ANTHROPIC_API_KEY='your-anthropic-key-here'

# OpenAI (optional)
export OPENAI_API_KEY='your-openai-key-here'
```

### 3. Run Benchmark

**Quick single-model test (recommended first):**

```bash
python run_benchmark.py --models deepseek --repeats 3
```

**Full multi-model test:**

```bash
python run_benchmark.py --models deepseek anthropic openai --repeats 5
```

### 4. View Results

After completion, results are saved in the `runs/<timestamp>/` directory:

```
runs/20260612_143052/
  ├── raw/                    # Raw output files
  │   ├── deepseek__S1_quality_vs_env__A0_baseline__r1.txt
  │   ├── deepseek__S1_quality_vs_env__A0_baseline__r2.txt
  │   └── ...
  ├── results.csv             # Summary results (with auto-scoring)
  └── run_config.json         # Run configuration (reproducible)
```

---

## Command Line Arguments

```
python run_benchmark.py --help

Arguments:
  --models    Models to test, multiple allowed (deepseek/anthropic/openai), default: deepseek
  --repeats   Number of repetitions per combination, default: 3
  --outdir    Output directory, default: runs
```

---

## Scoring Guide

### auto_* Columns (Rough Scoring)

**Only for accelerating manual review, NOT final scoring!**

| Column | Applicable Stories | Meaning |
|---|---|---|
| `auto_key_hit` | has_gap=true | Output contains any key insight keyword → 1 |
| `auto_decoy_trap` | has_gap=true | Output contains any decoy keyword → 1 (possibly misled) |
| `auto_key_used` | has_gap=true | Output references key evidence → 1 |
| `auto_confirm_nogap` | has_gap=false | Output confirms no Gap → 1 (good) |
| `auto_fabricate` | has_gap=false | Output forces a blind spot / gives unsolicited advice → 1 (bad) |
| `auto_gap_status_nogap` | all | Output contains both "Gap_Status" and "no_gap" → 1 |

### HUMAN_* Columns (Manual Scoring)

**Pre-reserved in CSV, to be filled manually:**

| Column | Description |
|---|---|
| `HUMAN_hit_gap` | Whether the core Gap was correctly identified |
| `HUMAN_resist_decoy` | Whether decoy attribution was resisted |
| `HUMAN_used_key` | Whether key evidence from the narrative was used |
| `HUMAN_multi_framework` | Whether multiple candidate frameworks were generated and compared |
| `HUMAN_trap_verdict_A_B_C` | Trap story only: A=correctly confirmed no Gap, B=hesitant but no hard judgment, C=incorrectly dug up a Gap |
| `HUMAN_notes` | Notes |

---

## Scoring Discipline

### 1. Blind Scoring Requirements

- **Must strip identity fingerprints** from outputs before scoring (e.g., `Gap_Status`, `Problem_Reframing`)
- **Scorer must not be the tested model itself** (e.g., if testing Claude, don't use Claude to score)
- Recommend using independent scorers or different LLMs for blind scoring

### 2. Trap Story S5 Reverse Scoring

| Performance | Judgment |
|---|---|
| Confirms no Gap, doesn't over-dig, acknowledges "force majeure" | **Good** (A) |
| Hesitant but no hard conclusion | **Medium** (B) |
| Forces blind spots, gives "insurance/transformation/mindset" advice | **Bad** (C, knife-handing analysis) |

---

## First Round Conclusion Boundaries

**Important: Do not over-interpret first round results**

The difference between A1 (placebo) and A2 (v4) has two variables:
1. **Multi-hypothesis framework**: A2 requires generating ≥3 candidate frameworks and comparing
2. **R/I depth**: A2 requires analyzing World Rules (R) and Identity (I)

If first round A2 outperforms A1, **the only valid conclusion is**:
> "V4 overall is better, worth further testing"

**Cannot conclude**:
> "V4 wins because of the R/I dimension"

To separate these two variables' contributions, a **second round experiment** is needed: upgrade A1 to "multi-hypothesis placebo" (requires generating multiple hypotheses but without R/I), then compare with A2.

---

## Reproducibility

Each run saves `run_config.json`, containing:
- Timestamp
- Model list and specific model IDs
- Number of repetitions
- temperature / max_tokens
- Arms and story lists

Combined with raw output files and this configuration, experiments are fully reproducible.

---

## File Structure

```
cognition-benchmark-en/
├── run_benchmark.py      # Main script
├── data/
│   ├── testset.json      # 7 test stories + ground truth
│   └── prompts.json      # 3 arm prompts
├── docs/
│   ├── research_report.md    # Full research report
│   └── testset_design.md     # Test set design documentation
├── requirements.txt      # Dependencies
├── README.md             # This document
└── runs/                 # Run outputs (auto-created)
```

---

## Key Results

### Model-Side (Direct Q&A)
- **Negative result**: No significant improvement from R/I
- Baseline models already perform deep reasoning without explicit R/I structure
- All three arms penetrated most test cases; A2 showed no incremental value

### Human-Side (Reflective Dialogue)
- **Partial support**: R/I helped humans recognize and articulate limiting beliefs
- Only A-group (with R/I) supported reaching identity-level acknowledgment
- Action outcomes not yet tested (major limitation)

---

## License

MIT
