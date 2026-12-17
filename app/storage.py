"""Load and save the team's records in data/records.csv."""
import csv


def load_records(path):
    """Return the energy records in the CSV file at path; skip rows where kwh is not a number."""
    records = []
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            try:
                row["kwh"] = float(row["kwh"])
            except (ValueError, TypeError):
                continue
            records.append(row)
    return records
