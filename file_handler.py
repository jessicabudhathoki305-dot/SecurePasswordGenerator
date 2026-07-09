from datetime import datetime


def save_password(password):
    """
    Save the generated password with the current date and time.
    """
    with open("password_history.txt", "a") as file:
        file.write(f"{datetime.now()} : {password}\n")


if __name__ == "__main__":
    test_password = input("Enter a password to save: ")
    save_password(test_password)
    print("Password saved successfully!")