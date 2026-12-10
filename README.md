# Skill-tag evaluation (corrected)

This package evaluates all 50 supplied synthetic job descriptions against the supplied 54-skill vocabulary.

## Reproduce
Run `python evaluation.py` using Python 3. It regenerates `skill_evaluation.csv` and prints aggregate metrics.

## Evaluation policy
- Mandatory skills are extracted only from explicit requirement clauses.
- Clear aliases are normalized: Excel, JS, Node, Postgres, Financial Modeling, and ML.
- `Social Media` is not treated as equivalent to `Social Media Marketing`.
- Nice-to-have skills are reported separately and are neutral in the primary precision/recall calculation.
- Unsupported raw tags are counted separately from accepted aliases.
- Tags are deduplicated after normalization.

## Corrected aggregate results
- Jobs: 50
- TP: 150
- FP: 30
- FN: 27
- Optional predictions: 20
- Precision: 83.3333%
- Recall: 84.7458%
- F1: 84.0336%
- Missed required-skill rate: 15.2542%
- Accepted alias occurrences: 16
- Unsupported raw-tag occurrences: 18

## Files
- `skill_evaluation.csv`: row-by-row labels for all 50 jobs
- `evaluation.py`: reproducible evaluation code
- `report.md`: written audit report
- `job-descriptions-tagged.csv`: original input
- `skill-list.csv`: original approved vocabulary

## AI-use disclosure
ChatGPT assisted with the evaluation policy, alias mapping, code, labels, calculations and report. Review and disclose any personal changes before submission. The parser is tailored to the supplied synthetic templates.