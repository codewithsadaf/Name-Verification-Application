import os
import app

def run_case(target, candidate):
    app.save_latest_name(target)
    return app.verify(candidate)["match"]

# ---------- Expected Matches ----------

def test_matches():
    cases = [
        ("Tyler Bliha", "Tlyer Bilha"),
        ("Al-Hilal", "alhilal"),
        ("Dargulov", "Darguloff"),
        ("Bob Ellensworth", "Robert Ellensworth"),
        ("Mohammed Al Fayed", "Muhammad Alfayed"),
        ("Sarah O'Connor", "Sara Oconnor"),
        ("Jonathon Smith", "Jonathan Smith"),
        ("Abdul Rahman ibn Saleh", "Abdulrahman ibn Saleh"),
        ("Al Hassan Al Saud", "Al-Hasan Al Saud"),
        ("Katherine McDonald", "Catherine Macdonald"),
        ("Yusuf Al Qasim", "Youssef Alkasim"),
        ("Steven Johnson", "Stephen Jonson"),
        ("Alexander Petrov", "Aleksandr Petrof"),
        ("Jean-Luc Picard", "Jean Luc Picard"),
        ("Mikhail Gorbachov", "Mikhail Gorbachev"),
        ("Elizabeth Turner", "Liz Turner"),
        ("Omar ibn Al Khattab", "Omar Ibn Alkhattab"),
        ("Sean O'Brien", "Shawn Obrien"),
    ]

    for t, c in cases:
        assert run_case(t, c) is True


# ---------- Expected Non-Matches ----------

def test_non_matches():
    cases = [
        ("Emanuel Oscar", "Belinda Oscar"),
        ("Michael Thompson", "Michelle Thompson"),
        ("Ali Hassan", "Hassan Ali"),
        ("John Smith", "James Smith"),
        ("Abdullah ibn Omar", "Omar ibn Abdullah"),
        ("Maria Gonzalez", "Mario Gonzalez"),
        ("Christopher Nolan", "Christian Nolan"),
        ("Ahmed Al Rashid", "Ahmed Al Rashidi"),
        ("Samantha Lee", "Samuel Lee"),
        ("Ivan Petrov", "Ilya Petrov"),
        ("Fatima Zahra", "Zahra Fatima"),
        ("William Carter", "Liam Carter"),
    ]

    for t, c in cases:
        assert run_case(t, c) is False
