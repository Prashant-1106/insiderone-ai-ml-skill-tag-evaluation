import csv, re
from pathlib import Path
from collections import Counter

P = Path(__file__).parent
ALIASES = {
    "Excel": "Microsoft Excel",
    "JS": "JavaScript",
    "Node": "Node.js",
    "Postgres": "PostgreSQL",
    "Financial Modeling": "Financial Modelling",
    "ML": "Machine Learning",
}
# "Social Media" is intentionally not mapped to "Social Media Marketing":
# it is related, but not a sufficiently precise synonym.

def read(name):
    with (P / name).open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

approved = {r["skill"] for r in read("skill-list.csv")}
rows = []
totals = Counter()

for r in read("job-descriptions-tagged.csv"):
    d = r["description"]
    m = re.search(
        r"(?:We need someone who knows |You must be comfortable with |Required: |You will use )(.+?)(?: every day)?\\. ",
        d
    )
    if not m:
        raise ValueError(f"Could not parse required skills for {r['jd_id']}")
    required = set(re.split(r", | and ", m.group(1)))
    if not required <= approved:
        raise ValueError(f"Unapproved ground truth in {r['jd_id']}: {required-approved}")

    tail = d[m.end():].split(". ")[0]
    optional = re.sub(
        r"^(Nice to have: |Bonus if you have used )| is a plus, not a must$",
        "", tail
    )
    if optional not in approved:
        raise ValueError(f"Could not parse optional skill for {r['jd_id']}: {optional}")

    raw = [x.strip() for x in r["model_tags"].split(";") if x.strip()]
    normalized = [ALIASES.get(x, x) for x in raw]
    pred = set(normalized)
    correct = pred & required
    optional_predicted = pred & {optional}
    wrong = pred - required - {optional}
    missing = required - pred

    raw_oov = [x for x in raw if x not in approved]
    accepted_aliases = [x for x in raw_oov if x in ALIASES]
    unsupported = [x for x in raw_oov if x not in ALIASES]
    join = lambda x: "; ".join(sorted(x))

    row = {
        "jd_id": r["jd_id"], "title": r["title"],
        "description": d, "model_tags": r["model_tags"],
        "required": join(required), "optional": optional,
        "correct": join(correct), "wrong": join(wrong),
        "optional_predicted": join(optional_predicted),
        "missing": join(missing),
        "accepted_aliases_normalized": join(
            [f"{x} -> {ALIASES[x]}" for x in accepted_aliases]
        ),
        "unsupported_raw_tags": join(unsupported),
        "TP": len(correct), "FP": len(wrong), "FN": len(missing),
        "optional_predicted_count": len(optional_predicted),
        "raw_tag_count": len(raw),
        "accepted_alias_count": len(accepted_aliases),
        "unsupported_raw_count": len(unsupported),
        "normalized_duplicate_count": len(raw) - len(pred),
    }
    rows.append(row)
    for k in ["TP", "FP", "FN", "optional_predicted_count",
              "raw_tag_count", "accepted_alias_count",
              "unsupported_raw_count", "normalized_duplicate_count"]:
        totals[k] += row[k]

with (P / "skill_evaluation.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys())
    w.writeheader()
    w.writerows(rows)

tp, fp, fn = totals["TP"], totals["FP"], totals["FN"]
precision = tp / (tp + fp) if tp + fp else 0
recall = tp / (tp + fn) if tp + fn else 0
f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0
miss_rate = fn / (tp + fn) if tp + fn else 0

print("Jobs:", len(rows))
print("Counts:", dict(totals))
print(f"Precision (optional predictions neutral): {precision:.4%}")
print(f"Recall: {recall:.4%}")
print(f"F1: {f1:.4%}")
print(f"Missed required-skill rate: {miss_rate:.4%}")
