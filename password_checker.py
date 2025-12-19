# file: password_checker.py
import re

UPPER_RE = re.compile(r"[A-Z]")
LOWER_RE = re.compile(r"[a-z]")
DIGIT_RE = re.compile(r"\d")
SYMBOL_RE = re.compile(r"[^\w]")  # non-alphanumeric


def check_password(password: str):
    missing = []

    has_upper = bool(UPPER_RE.search(password))
    has_lower = bool(LOWER_RE.search(password))
    has_digit = bool(DIGIT_RE.search(password))
    has_symbol = bool(SYMBOL_RE.search(password))

    if not has_upper:
        missing.append("at least one uppercase letter")
    if not has_lower:
        missing.append("at least one lowercase letter")
    if not has_digit:
        missing.append("at least one number")
    if not has_symbol:
        missing.append("at least one symbol (e.g. @, #, !)")
    if len(password) < 8:
        missing.append("minimum length of 8 characters")

    # strength
    conditions_met = sum([has_upper, has_lower, has_digit, has_symbol])  # 0–4
    if len(password) < 6 or conditions_met <= 1:
        strength = "Weak"
    elif conditions_met == 2 or conditions_met == 3:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, missing


def main():
    pwd = input("Enter a password: ")
    strength, missing = check_password(pwd)

    print(f"\nPassword strength: {strength}")
    if missing:
        print("Missing:")
        for m in missing:
            print(f"- {m}")
    else:
        print("All conditions satisfied!")

if __name__ == "__main__":
    main()
