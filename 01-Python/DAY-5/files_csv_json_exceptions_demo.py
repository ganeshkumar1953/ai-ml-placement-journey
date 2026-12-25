"""Files, CSV, JSON and exception handling - one runnable demo."""
import csv
import json
import os
from datetime import datetime

DATA_DIR = "demo_data"
os.makedirs(DATA_DIR, exist_ok=True)


# ---------- 1. Files ----------
def demo_files():
    print("=== FILES ===")
    path = os.path.join(DATA_DIR, "notes.txt")

    # 'w' creates/overwrites, 'a' appends, 'r' reads (default)
    with open(path, "w", encoding="utf-8") as f:
        f.write("line one\n")
        f.writelines(["line two\n", "line three\n"])
    with open(path, "a", encoding="utf-8") as f:
        f.write("line four\n")

    with open(path, encoding="utf-8") as f:
        for number, line in enumerate(f, start=1):
            print(number, line.rstrip("\n"))

    try:
        open(os.path.join(DATA_DIR, "missing.txt"), encoding="utf-8")
    except FileNotFoundError as err:
        print("Missing file ->", type(err).__name__, "|", err)


# ---------- 2. CSV ----------
def demo_csv():
    print("\n=== CSV ===")
    path = os.path.join(DATA_DIR, "students.csv")
    rows = [
        {"name": "Karthi", "rollno": 101, "remarks": "good, keeps improving"},
        {"name": "Sourav", "rollno": 102, "remarks": 'said "hi"'},
    ]
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "rollno", "remarks"])
        writer.writeheader()
        writer.writerows(rows)

    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            # every value read back is a string
            print(row, "| rollno type:", type(row["rollno"]).__name__)
            print("   as int:", int(row["rollno"]) + 1)


# ---------- 3. JSON ----------
def demo_json():
    print("\n=== JSON ===")
    student = {
        "name": "Karthi",
        "rollno": 101,
        "marks": {"python": 88, "java": 91},
        "active": True,
        "backlog": None,
        "skills": ("python", "sql"),   # tuple becomes a list in JSON
    }
    path = os.path.join(DATA_DIR, "student.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(student, f, indent=4)

    with open(path, encoding="utf-8") as f:
        loaded = json.load(f)
    print("loaded:", loaded)
    print("active ->", loaded["active"], type(loaded["active"]).__name__)
    print("backlog ->", loaded["backlog"])
    print("skills ->", loaded["skills"], type(loaded["skills"]).__name__)

    print("dumps:", json.dumps({"b": 2, "a": 1}, sort_keys=True))
    print("loads:", json.loads('{"x": [1, 2.5, "hi"]}'))

    try:
        json.loads('{"name": "Karthi",}')          # trailing comma is invalid
    except json.JSONDecodeError as err:
        print("Bad JSON ->", err, "| line", err.lineno, "col", err.colno)

    try:
        json.dumps({"when": datetime(2026, 12, 25)})   # datetime is not JSON
    except TypeError as err:
        print("Not serialisable ->", err)
    print("with default=str:", json.dumps({"when": datetime(2026, 12, 25)}, default=str))


# ---------- 4. Exceptions ----------
class InsufficientFundsError(Exception):
    """User-defined exception with extra information attached."""

    def __init__(self, balance, requested):
        self.balance = balance
        self.requested = requested
        super().__init__(f"balance={balance}, requested={requested}")


def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    if amount > balance:
        raise InsufficientFundsError(balance, amount)
    return balance - amount


def load_config(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError as err:
        # chain: the new error keeps the original as its cause
        raise RuntimeError(f"config missing: {path}") from err


def demo_exceptions():
    print("\n=== EXCEPTIONS ===")
    for a, b in [(10, 2), (10, 0), ("ten", 2)]:
        try:
            result = a / b
        except ZeroDivisionError:
            print("cannot divide by zero")
        except TypeError as err:
            print("type problem ->", err)
        else:                       # runs only if NO exception
            print("result:", result)
        finally:                    # runs always
            print("finished", a, b)

    try:
        withdraw(1000, 2000)
    except InsufficientFundsError as err:
        print("Custom error ->", err, "| short by", err.requested - err.balance)
    except ValueError as err:
        print("Bad value ->", err)

    print("after withdraw(1000, 300):", withdraw(1000, 300))

    try:
        load_config(os.path.join(DATA_DIR, "no_such_config.json"))
    except RuntimeError as err:
        print("RuntimeError ->", err)
        print("  caused by ->", type(err.__cause__).__name__)


if __name__ == "__main__":
    demo_files()
    demo_csv()
    demo_json()
    demo_exceptions()
