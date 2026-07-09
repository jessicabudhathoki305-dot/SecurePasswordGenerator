import secrets
import string
import random


def generate_password(length, use_upper, use_lower, use_digits, use_symbols):

    if length < 4:
        raise ValueError("Password length must be at least 4.")

    characters = ""
    password = []

    # Guarantee one uppercase letter
    if use_upper:
        characters += string.ascii_uppercase
        password.append(secrets.choice(string.ascii_uppercase))

    # Guarantee one lowercase letter
    if use_lower:
        characters += string.ascii_lowercase
        password.append(secrets.choice(string.ascii_lowercase))

    # Guarantee one digit
    if use_digits:
        characters += string.digits
        password.append(secrets.choice(string.digits))

    # Guarantee one symbol
    if use_symbols:
        characters += string.punctuation
        password.append(secrets.choice(string.punctuation))

    # If nothing selected
    if not characters:
        raise ValueError("Please select at least one character type.")

    # Fill the remaining characters
    while len(password) < length:
        password.append(secrets.choice(characters))

    # Shuffle so guaranteed characters aren't always first
    random.shuffle(password)

    return "".join(password)