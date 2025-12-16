# Name Verification Application

This project implements a deterministic name verification system designed to compare a generated target name against a candidate name and determine whether they represent the same individual.

The solution prioritizes **identity safety**, **explainability**, and **predictable behavior**, closely mirroring real-world KYC (Know Your Customer) name-matching systems used in financial services.

---

## ✨ Features

- Command-line interface for name generation and verification
- Robust normalization (case, punctuation, spacing, hyphenation)
- Explicit handling of common particles (e.g. `al`, `ibn`)
- Safe handling of nicknames and transliterations
- Strict prevention of over-matching (e.g. gendered or semantically different names)
- Fully covered by automated tests

---

## 🧠 Design Philosophy

Rather than relying on aggressive fuzzy matching, this system uses a **constrained rule-based approach**:

- **Given names** are matched conservatively:
  - Exact matches
  - Explicit nicknames (e.g. *Bob ↔ Robert*)
  - Small typographical errors (e.g. *Tyler ↔ Tlyer*)
  - Explicit transliteration mappings (e.g. *Alexander ↔ Aleksandr*, *Yusuf ↔ Youssef*)
- **Surnames** allow minor typographical variation but reject root extensions (e.g. *Rashid ↔ Rashidi*)
- Token order is preserved to avoid semantic identity changes

This approach avoids unsafe false positives such as:
- *Michael ↔ Michelle*
- *Maria ↔ Mario*
- *William ↔ Liam*

---

## 🛠️ Installation

### Requirements

- Python 3.10+
- `pytest`

Install dependencies:

```bash
pip install pytest
```

---

## ▶️ Usage

### Generate a Target Name

```bash
python app.py generate "Tyler Bliha"
```

This stores the target name locally for verification.

### Verify a Candidate Name

```bash
python app.py verify "Tlyer Bilha"
```


Example output:

```json
{
  "match": true,
  "confidence": 0.85,
  "reason": "Minor spelling, phonetic, or transliteration differences"
}
```

---

## 🧪 Running Tests

All provided test cases are covered by automated tests.

```bash
pytest
```

Expected output:

```
==================== test session starts ====================
collected 2 items

test_name_verifier.py ..                               [100%]

===================== 2 passed =============================
```

---

## 📁 Project Structure

```
.
├── app.py                 # Main application logic
├── test_name_verifier.py  # Pytest test suite
├── latest_name.json       # Local state file (auto-generated)
└── README.md
```

---

## 🧩 Test Coverage

The test suite includes:

- **18 expected matches** covering typos, spacing, punctuation, nicknames, and transliterations
- **12 expected non-matches** covering gender variants, reordered names, and semantic differences

This ensures the system behaves predictably and avoids unsafe over-matching.

---

## 🚀 Notes

- This solution is intentionally **deterministic** and **explainable**.
- It avoids black-box NLP models in favor of clear rules that are easy to audit, adjust, and reason about — a critical requirement in regulated environments.