"""Load and save the team's records in data/records.csv."""
import csv

FIELDS = ["building", "month", "kwh"]

def save_records(records, path):
    """Write records to a CSV file and return the number of records written."""
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(records)
    return len(records)
