"""
Password Generator
Author: [Your Name]
A flexible password generator with customizable character sets and strength checking.
"""
import random
import string

def get_character_sets(use_uppercase, use_lowercase, use_digits, use_special):
    characters = ""
    if use_uppercase: characters += string.ascii_uppercase
    if use_lowercase: characters += string.ascii_lowercase
    if use_digits: characters += string.digits
    if use_special: characters += "!@#$%^&*()-_=+[]{}|;:,.<>?"
    return characters

def generate_password(length, characters):
    if not characters: return None
    return "".join(random.choice(characters) for _ in range(length))

def check_password_strength(password):
    score = 0
    feedback = []
    if len(password) >= 8: score += 1
    if len(password) >= 12: score += 1
    if len(password) >= 16: score += 1
    if any(c.isupper() for c in password): score += 1
    else: feedback.append("Add uppercase letters")
    if any(c.islower() for c in password): score += 1
    else: feedback.append("Add lowercase letters")
    if any(c.isdigit() for c in password): score += 1
    else: feedback.append("Add numbers")
    if any(c in "!@#$%^&*()-_=+[]{}|;:,.<>?" for c in password): score += 1
    else: feedback.append("Add special characters")
    if score <= 2: strength = "Weak"
    elif score <= 4: strength = "Moderate"
    elif score <= 6: strength = "Strong"
    else: strength = "Very Strong"
    return strength, feedback

def get_yes_no_input(prompt):
    while True:
        response = input(prompt).strip().lower()
        if response in ['y', 'yes']: return True
        elif response in ['n', 'no']: return False
        else: print("Please enter 'y' or 'n'.")

def display_menu():
    print("\n" + "=" * 45)
    print("         PASSWORD GENERATOR")
    print("=" * 45)
    print("1. Generate password with custom settings")
    print("2. Generate quick strong password")
    print("3. Generate multiple passwords")
    print("4. Check password strength")
    print("5. Exit")
    print("=" * 45)

def generate_custom_password():
    print("\n--- Custom Password Settings ---")
    while True:
        try:
            length = int(input("Enter password length (4-50): "))
            if 4 <= length <= 50: break
            print("Please enter a number between 4 and 50.")
        except ValueError: print("Please enter a valid number.")
    print("\nInclude the following character types?")
    use_upper = get_yes_no_input("Uppercase letters (A-Z)? [y/n]: ")
    use_lower = get_yes_no_input("Lowercase letters (a-z)? [y/n]: ")
    use_digits = get_yes_no_input("Numbers (0-9)? [y/n]: ")
    use_special = get_yes_no_input("Special characters (!@#$...)? [y/n]: ")
    if not any([use_upper, use_lower, use_digits, use_special]):
        print("\nError: You must select at least one character type!")
        return
    characters = get_character_sets(use_upper, use_lower, use_digits, use_special)
    password = generate_password(length, characters)
    print("\n" + "-" * 45)
    print(f"Generated Password: {password}")
    strength, feedback = check_password_strength(password)
    print(f"Password Strength: {strength}")
    if feedback:
        print("Tips to improve:")
        for tip in feedback: print(f"  - {tip}")
    print("-" * 45)

def generate_quick_password():
    print("\n--- Quick Strong Password ---")
    characters = get_character_sets(True, True, True, True)
    password = generate_password(16, characters)
    print(f"\nGenerated Password: {password}")
    print("Length: 16 characters")
    strength, _ = check_password_strength(password)
    print(f"Strength: {strength}")

def generate_multiple_passwords():
    print("\n--- Generate Multiple Passwords ---")
    while True:
        try:
            count = int(input("How many passwords? (1-20): "))
            if 1 <= count <= 20: break
            print("Please enter a number between 1 and 20.")
        except ValueError: print("Please enter a valid number.")
    while True:
        try:
            length = int(input("Password length (4-50): "))
            if 4 <= length <= 50: break
            print("Please enter a number between 4 and 50.")
        except ValueError: print("Please enter a valid number.")
    characters = get_character_sets(True, True, True, True)
    print(f"\n--- {count} Generated Passwords (Length: {length}) ---")
    for i in range(count):
        print(f"{i + 1}. {generate_password(length, characters)}")

def check_user_password():
    print("\n--- Password Strength Checker ---")
    password = input("Enter password to check: ")
    strength, feedback = check_password_strength(password)
    print(f"\nPassword Length: {len(password)}")
    print(f"Strength: {strength}")
    if feedback:
        print("\nSuggestions to improve:")
        for tip in feedback: print(f"  - {tip}")
    else:
        print("\nGreat! Your password meets all criteria.")

def main():
    print("Welcome to Password Generator!")
    while True:
        display_menu()
        try:
            choice = int(input("Enter your choice (1-5): "))
        except ValueError:
            print("Please enter a valid number."); continue
        if choice == 1: generate_custom_password()
        elif choice == 2: generate_quick_password()
        elif choice == 3: generate_multiple_passwords()
        elif choice == 4: check_user_password()
        elif choice == 5: print("\nStay secure! Goodbye!"); break
        else: print("Invalid choice. Please enter 1-5.")

if __name__ == "__main__":
    main()
