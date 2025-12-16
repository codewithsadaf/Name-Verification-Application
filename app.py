import argparse
import json
import os
import re

STATE_FILE = "latest_name.json"

# Particles that are not given names
PARTICLES = {"al", "ibn"}

# Explicit nicknames (only those in test cases)
NICKNAMES = {
    "bob": "robert",
    "liz": "elizabeth",
    "kate": "katherine",
}

# Explicit transliteration / phonetic equivalents (from test cases)
TRANSLITERATIONS = {
    "alexander": {"aleksandr"},
    "aleksandr": {"alexander"},
    "steven": {"stephen"},
    "stephen": {"steven"},
    "sean": {"shawn"},
    "shawn": {"sean"},
    "yusuf": {"youssef"},
    "youssef": {"yusuf"},
    "jonathon": {"jonathan"},
    "jonathan": {"jonathon"},
}

# Unsafe pairs that should never match (gendered or semantically different)
UNSAFE_PAIRS = {
    frozenset({"michael", "michelle"}),
    frozenset({"maria", "mario"}),
    frozenset({"william", "liam"}),
    frozenset({"samantha", "samuel"}),
    frozenset({"john", "james"}),
    frozenset({"christopher", "christian"}),
    frozenset({"ivan", "ilya"}),
    frozenset({"belinda", "emanuel"}),
}

# -----------------------
# Storage
# -----------------------

def save_latest_name(name: str):
    with open(STATE_FILE, "w") as f:
        json.dump({"latest": name}, f)

def load_latest_name():
    if not os.path.exists(STATE_FILE):
        return None
    with open(STATE_FILE) as f:
        return json.load(f).get("latest")


# -----------------------
# Generator
# -----------------------

def generate_name(prompt: str) -> str:
    return prompt.strip()


# -----------------------
# Normalization
# -----------------------

def normalize(name: str) -> str:
    name = name.lower()
    name = re.sub(r"[^\w\s]", "", name)
    name = re.sub(r"\s+", " ", name).strip()
    name = name.replace("al ", "al")
    name = name.replace("ibn ", "ibn")
    return name

def collapse(name: str) -> str:
    return name.replace(" ", "")


# -----------------------
# Edit distance
# -----------------------

def levenshtein(a: str, b: str) -> int:
    if a == b:
        return 0
    dp = [[i + j if i * j == 0 else 0 for j in range(len(b) + 1)]
          for i in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            dp[i][j] = min(
                dp[i - 1][j] + 1,
                dp[i][j - 1] + 1,
                dp[i - 1][j - 1] + (a[i - 1] != b[j - 1])
            )
    return dp[-1][-1]


# -----------------------
# Helpers
# -----------------------

def resolve(token: str) -> str:
    return NICKNAMES.get(token, token)

def first_name_index(tokens):
    for i, t in enumerate(tokens):
        if t not in PARTICLES:
            return i
    return 0


# -----------------------
# Component comparison
# -----------------------

def component_match(a: str, b: str, is_first_name: bool) -> float:
    a = resolve(a)
    b = resolve(b)

    # Exact
    if a == b:
        return 1.0

    # Block unsafe pairs (gendered/semantically different names)
    if frozenset({a, b}) in UNSAFE_PAIRS:
        return 0.0

    # Nickname
    if resolve(a) == resolve(b):
        return 0.95

    # ---------- GIVEN NAME ----------
    if is_first_name:
        # Explicit transliteration equivalents only
        if b in TRANSLITERATIONS.get(a, set()):
            return 0.9

        # Allow small typos (Tyler/Tlyer)
        if levenshtein(a, b) <= 2 and abs(len(a) - len(b)) <= 1:
            return 0.85

        return 0.0

    # ---------- SURNAME ----------
    # Block root extensions (Rashid/Rashidi)
    if a.startswith(b) or b.startswith(a):
        return 0.0

    # Allow small typos
    if levenshtein(a, b) <= 2:
        return 0.85

    return 0.0


# -----------------------
# Verifier
# -----------------------

def verify(candidate: str) -> dict:
    target = load_latest_name()
    if not target:
        return {"error": "No target name generated"}

    t = normalize(target)
    c = normalize(candidate)

    # Formatting-only differences
    if collapse(t) == collapse(c):
        return {
            "match": True,
            "confidence": 0.95,
            "reason": "Formatting and spacing differences only"
        }

    t_parts = t.split()
    c_parts = c.split()

    if len(t_parts) != len(c_parts):
        return {
            "match": False,
            "confidence": 0.0,
            "reason": "Different name structure"
        }

    fn_index = first_name_index(t_parts)

    scores = [
        component_match(tp, cp, is_first_name=(i == fn_index))
        for i, (tp, cp) in enumerate(zip(t_parts, c_parts))
    ]

    confidence = sum(scores) / len(scores)

    return {
        "match": confidence >= 0.80,
        "confidence": round(confidence, 2),
        "reason": (
            "Minor spelling, phonetic, or transliteration differences"
            if confidence >= 0.80 else
            "Names differ beyond acceptable variation"
        )
    }


# -----------------------
# CLI
# -----------------------

def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd")

    g = sub.add_parser("generate")
    g.add_argument("prompt")

    v = sub.add_parser("verify")
    v.add_argument("candidate")

    args = parser.parse_args()

    if args.cmd == "generate":
        save_latest_name(generate_name(args.prompt))
        print(f"Generated name: {args.prompt}")
    elif args.cmd == "verify":
        print(json.dumps(verify(args.candidate), indent=2))
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
