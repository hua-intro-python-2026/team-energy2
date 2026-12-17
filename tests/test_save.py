# Εισαγάγω τη συνάρτηση από το αρχείο storage.py
from app.storage import save_records

# Ελέγχω αν επιστρέφεται το σωστό πλήθος εγγραφών
def test_save_returns_count(tmp_path):
    records = [ # Δημιουργώ μια λίστα με δύο λεξικά
        {"building": "B", "month": "2026-01", "kwh": 125.5},
        {"building": "C", "month": "2026-01", "kwh": 98.2}
    ]
    # Ορίζω τη διαδρομή του προσωρινού αρχείου "test.csv"
    path = tmp_path / "test.csv"

    # Καλώ τη συνάρτηση και κρατάω την επιστρεφόμενη τιμή
    result = save_records(records, path)

    # Ελέγχω αν επιστρέφει τον αριθμό 2
    assert result == 2

# Ελέγχω αν αποθηκεύονται σωστά τα δεδομένα στο CSV
def test_save_writes_csv(tmp_path):

    # Δημιουργώ δύο δοκιμαστικές εγγραφές
    records = [
        {"building": "B", "month": "2026-01", "kwh": 125.5},
        {"building": "C", "month": "2026-01", "kwh": 98.2}
    ]

    # Ορίζω τη διαδρομή του προσωρινού αρχείου
    path = tmp_path / "test.csv"
    # Καλώ τη συνάρτηση για να αποθηκεύσει τις εγγραφές
    save_records(records, path)

    # Διαβάζω το αρχείο και μετατρέπω τις γραμμές του σε λίστα
    lines = path.read_text(encoding="utf-8").splitlines()

    assert lines == [ # Ελέγχω αν οι γραμμές είναι ακριβώς αυτές που περιμένω
        "building,month,kwh", # Αναμενόμενη κεφαλίδα
        "B,2026-01,125.5", # Αναμενόμενη πρώτη εγγραφή
        "C,2026-01,98.2"  # Αναμενόμενη δεύτερη εγγραφή
    ]


# Ελέγχω τη συμπεριφορά της συνάρτησης όταν δεν υπάρχουν εγγραφές
def test_save_empty_records(tmp_path):
    records = [] # Δημιουργώ μια κενή λίστα

    # Ορίζω τη διαδρομή του προσωρινού αρχείου
    path = tmp_path / "test.csv"

    # Καλώ τη συνάρτηση και κρατάω την επιστρεφόμενη τιμή
    result = save_records(records, path)

    # Ελέγχω αν επιστρέφει μηδέν εγγραφές
    assert result == 0

    # Διαβάζω το αρχείο και μετατρέπω τις γραμμές του σε λίστα
    lines = path.read_text(encoding="utf-8").splitlines()

    # Ελέγχω αν υπάρχει μόνο η κεφαλίδα
    assert lines == ["building,month,kwh"]