# Skill tag quality audit

**Dataset:** 50 synthetic job descriptions  
**Approved vocabulary:** 54 skills

## 1. Evaluation method

Use explicit requirement clauses as ground truth. Accept exact skills and clear aliases: Excel, JS, Node, Postgres, Financial Modeling and ML. Do not equate generic API with REST APIs. Optional skills are neutral: neither required hits nor errors, and their absence is not a miss. Do not infer skills from titles or company names. Deduplicate normalized tags per job; separately flag raw tags outside the approved vocabulary.

## 2. Results

Across 50 jobs: 177 required skills and 200 predictions. Of these predictions, 150 are correct required skills, 30 are wrong and 20 are optional. There are 27 missed required skills.

- Precision excluding optional predictions = 150/180 = **83.33%**
- Recall = 150/177 = **84.75%**
- F1 = **84.03%**
- Missed required-skill rate = 27/177 = **15.25%**
- Required-only precision counting optional predictions as errors = 150/200 = **75.00%**
- If optional skills count as valid, precision = 170/200 = **85.00%**
- Accepted alias occurrences = **16**
- Unsupported raw-tag occurrences = **18**

## 3. Failure patterns

- **Unsupported or overly broad tags:** examples include SAP, Blockchain and generic API where REST APIs is required.
- **Missing explicit requirements:** some predictions omit skills stated directly in mandatory clauses.
- **Optional skills mixed with requirements:** optional predictions should be reported separately and not treated as mandatory matches.

## 4. Improvement proposal

Introduce a requirement-aware extraction and validation step: extract skills from mandatory clauses, map known aliases to approved names, and store optional skills separately. Compare the revised model against the same frozen labels, reporting precision, recall, F1 and vocabulary violations; then test on new independently labeled descriptions to check generalization. No improvement has yet been measured.

## AI-use disclosure

ChatGPT assisted with the evaluation policy, alias mapping, code, labels, calculations and report. Review and disclose any personal changes before submission. The parser is tailored to the supplied synthetic templates.
