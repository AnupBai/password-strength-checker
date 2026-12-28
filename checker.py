#!/usr/bin/env python3
"""Password strength checker. Nothing you type is saved or sent anywhere."""
import getpass
import sys
from pathlib import Path

BANNED_FILE = Path(__file__).resolve().parent / "banned_passwords.txt"
MIN_LENGTH = 8    # shorter than this is always weak
GOOD_LENGTH = 12  # recommended length

# Common look-alike swaps, so "P@$$w0rd" is still seen as "password"
LOOKALIKES = str.maketrans("@$0134!5", "asoieais")


def load_banned(path=BANNED_FILE):
    """Read the banned list into a set, skipping blank lines and comments."""
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    return {l.strip().lower() for l in lines if l.strip() and not l.startswith("#")}


def is_banned(password, banned):
    """True if the password, or a simple disguise of it, is in the list."""
    lower = password.lower()
    # Remove digits and symbols from the end: "dragon2024!" -> "dragon"
    stem = lower.rstrip("0123456789!@#$%^&*._-?")
    candidates = {lower, stem, lower.translate(LOOKALIKES), stem.translate(LOOKALIKES)}
    return bool(candidates & banned)


def has_sequence(password, size=4):
    """Detect runs such as 1234, abcd or 4321."""
    text = password.lower()
    for i in range(len(text) - size + 1):
        chunk = text[i:i + size]
        steps = {ord(b) - ord(a) for a, b in zip(chunk, chunk[1:])}
        if chunk.isalnum() and steps in ({1}, {-1}):
            return True
    return False


def has_repeat(password, size=3):
    """Detect the same character repeated, such as aaa."""
    return any(len(set(password[i:i + size])) == 1
               for i in range(len(password) - size + 1))


def check_password(password, banned):
    """Return (score from 0 to 5, rating, list of suggestions)."""
    if is_banned(password, banned):
        return 0, "BANNED", ["This is a common password. Choose a completely different one."]

    tips = []
    score = 0

    # Length matters most: up to 3 points
    for length in (MIN_LENGTH, GOOD_LENGTH, 16):
        if len(password) >= length:
            score += 1
    if len(password) < GOOD_LENGTH:
        tips.append(f"Use at least {GOOD_LENGTH} characters.")

    # Variety: up to 2 points
    kinds = sum([
        any(c.islower() for c in password),
        any(c.isupper() for c in password),
        any(c.isdigit() for c in password),
        any(not c.isalnum() for c in password),
    ])
    if kinds >= 2:
        score += 1
    if kinds >= 3:
        score += 1
    else:
        tips.append("Mix upper case, lower case, digits and symbols.")

    # Penalties for predictable patterns
    if has_sequence(password):
        score -= 1
        tips.append("Avoid sequences like 1234 or abcd.")
    if has_repeat(password):
        score -= 1
        tips.append("Avoid repeated characters like aaa.")

    score = max(score, 0)
    if len(password) < MIN_LENGTH:
        score = min(score, 1)

    if score <= 1:
        rating = "WEAK"
    elif score <= 3:
        rating = "MEDIUM"
    else:
        rating = "STRONG"
    return score, rating, tips


def main():
    try:
        banned = load_banned()
    except OSError as error:
        sys.exit(f"Cannot read the banned password list: {error}")

    print("=== Password Strength Checker ===")
    print("Your typing is hidden. Press Enter on an empty line to quit.")

    while True:
        try:
            password = getpass.getpass("\nEnter a password: ")
        except (KeyboardInterrupt, EOFError):
            print()
            break
        if not password:
            break

        score, rating, tips = check_password(password, banned)
        print(f"Strength: {rating}  [{'#' * score}{'-' * (5 - score)}] {score}/5")
        for tip in tips:
            print(f"  * {tip}")

    print("Goodbye!")


if __name__ == "__main__":
    main()
