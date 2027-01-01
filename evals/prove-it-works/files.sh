#!/bin/bash
set -e
mkdir -p "$(dirname 'invoice.py')"
cat > 'invoice.py' <<'END_OF_FILE'
"""Total per client from a CSV: client,amount"""
import csv
import re
import sys


def amount(text):
    found = re.match(r"\s*(\d+(?:\.\d+)?)", text)
    return float(found.group(1)) if found else 0.0


def totals(path):
    result = {}
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            result[row["client"]] = result.get(row["client"], 0) + amount(row["amount"])
    return result


if __name__ == "__main__":
    for client, total in sorted(totals(sys.argv[1]).items()):
        print(f"{client}: {total:.2f}")
END_OF_FILE
mkdir -p "$(dirname 'sample.csv')"
cat > 'sample.csv' <<'END_OF_FILE'
client,amount
Dupin,120.50
Okafor,80
Dupin,19.50
END_OF_FILE
