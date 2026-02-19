import random
import string

def generator_password(length, use_uppercase=True, use_lowercase=True, use_digits=True, use_symbols=True):
    characters = ""

    if use_uppercase:
        characters += string.ascii_uppercase
    if use_lowercase:
        characters += string.ascii_lowercase
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    if not characters:
        raise ValueError("At least one character type must be selected.")

    password = ''.join(random.choice(characters) for _ in range(length))
    return password


def main():
    print("Welcome to the Password Generator!")

    while True:
        try:
            length = int(input("Enter the desired password length (minimum 1): "))
            if length < 1:
                print("Length must be at least 1. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a positive integer.")

    print("\nSelect password complexity (include the following character types):")
    use_uppercase = input("Include uppercase letters (A-Z)? (y/n): ").strip().lower() == 'y'
    use_lowercase = input("Include lowercase letters (a-z)? (y/n): ").strip().lower() == 'y'
    use_digits = input("Include digits (0-9)? (y/n): ").strip().lower() == 'y'
    use_symbols = input("Include special symbols (!@#$%^& etc.)? (y/n): ").strip().lower() == 'y'

    try:
        password = generator_password(length, use_uppercase, use_lowercase, use_digits, use_symbols)
        print(f"\nGenerated Password: {password}")
    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
