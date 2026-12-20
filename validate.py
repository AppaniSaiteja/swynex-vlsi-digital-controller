#!/usr/bin/env python3
import csv, sys

def evaluate(row):
    keys = ("reset", "enable", "input_a", "input_b")
    for key in keys:
        if row.get(key, "").strip() == "":
            return "INVALID_MISSING_INPUT"
    values = {}
    for key in keys:
        try:
            values[key] = int(row[key])
        except ValueError:
            return "INVALID_NON_BINARY_INPUT"
        if values[key] not in (0, 1):
            return "INVALID_NON_BINARY_INPUT"
    return int(values["reset"] == 0 and values["enable"] == 1
               and values["input_a"] == 1 and values["input_b"] == 1)

source = sys.argv[1] if len(sys.argv) > 1 else "practice-data.csv"
destination = sys.argv[2] if len(sys.argv) > 2 else "working-output-reproduced.csv"
with open(source, newline="", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))
for row in rows:
    obs = evaluate(row)
    row["observed_output"] = str(obs)
    row["matches_expected"] = str(obs == int(row["expected_output"])) if isinstance(obs, int) else "NOT_COMPARABLE"
fields = list(rows[0].keys())
with open(destination, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
print(f"Processed {len(rows)} rows. Output: {destination}")
print("All records match." if all(r["matches_expected"] == "True" for r in rows) else "Review mismatches.")
