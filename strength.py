import string


def check_strength(password):
    score = 0

    # Length check
    if len(password) >= 8:
        score += 1

    if len(password) >= 12:
        score += 1

    # Character type checks
    if any(char.islower() for char in password):
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    if any(char in string.punctuation for char in password):
        score += 1

    # Decide strength
    if score <= 2:
        return "Weak"

    elif score <= 4:
        return "Medium"

    else:
        return "Strong"


if __name__ == "__main__":
    password = input("Enter a password: ")
    print("Strength:", check_strength(password))