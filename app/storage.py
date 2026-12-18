# Περιγραφή του σκοπού του αρχείου storage.py
"""Load and save the team's records in data/records.csv."""

# Εισάγουμε τη βιβλιοθήκη csv για τη διαχείριση αρχείων CSV
import csv

# Ορίζουμε τα ονόματα και τη σειρά των στηλών του αρχείου CSV
FIELDS = ["building", "month", "kwh"]

# Ορίζουμε μια συνάρτηση που δέχεται τις εγγραφές (records)
# και τη διαδρομή του αρχείου στο οποίο θα αποθηκευτούν (path)
def save_records(records, path):

    # Περιγραφή του σκοπού της συνάρτησης
    """Write records to a CSV file and return the number of records written."""

    # Ανοίγουμε το αρχείο που βρίσκεται στη διαδρομή path
    # Το "w" δηλώνει ότι ανοίγουμε το αρχείο για εγγραφή
    # Αν το αρχείο υπάρχει ήδη, διαγράφεται το προηγούμενο περιεχόμενό του
    # Αν δεν υπάρχει, δημιουργείται ένα νέο αρχείο
    # Το encoding="utf-8" καθορίζει την κωδικοποίηση των χαρακτήρων
    # Το newline="" εξασφαλίζει τη σωστή διαχείριση των αλλαγών γραμμής από τη csv
    # Το f είναι η μεταβλητή που αναφέρεται στο ανοιχτό αρχείο
    # Η χρήση του with εξασφαλίζει ότι το αρχείο θα κλείσει αυτόματα
    with open(path, "w", encoding="utf-8", newline="") as f:

        # Δημιουργούμε ένα αντικείμενο writer, το οποίο μας επιτρέπει
        # να γράφουμε εγγραφές που έχουν τη μορφή λεξικών στο αρχείο CSV
        # Το fieldnames=FIELDS καθορίζει τα ονόματα και τη σειρά των στηλών
        writer = csv.DictWriter(f, fieldnames=FIELDS)

        # Γράφουμε στην πρώτη γραμμή του αρχείου τα ονόματα των στηλών
        writer.writeheader()

        # Γράφουμε όλες τις εγγραφές της λίστας records στο αρχείο CSV
        # Κάθε λεξικό αντιστοιχεί σε μία γραμμή του αρχείου
        writer.writerows(records)

    # Επιστρέφουμε το συνολικό πλήθος των εγγραφών που αποθηκεύτηκαν
    # Η len(records) υπολογίζει πόσα στοιχεία περιέχει η λίστα records
    return len(records)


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