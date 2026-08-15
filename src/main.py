"""Text Readability Analysis Functional

Calculates simple sentence and word length readability indicators.

Owner: Kholipha Ahmmad Al-Amin
"""
import csv
import json
from pathlib import Path
from statistics import mean

DATA = Path(__file__).resolve().parents[1] / "data" / "sample.csv"

def analyze(path=DATA):
    with open(path, newline="", encoding="utf-8") as handle:
        rows=list(csv.DictReader(handle))
    values=[float(row["value"]) for row in rows]
    threshold=8
    return {"rows":len(rows),"total":round(sum(values),2),"average":round(mean(values),2),"minimum":min(values),"maximum":max(values),"above_threshold":sum(v >= threshold for v in values),"threshold":threshold}

if __name__ == "__main__":
    print(json.dumps(analyze(), indent=2))
