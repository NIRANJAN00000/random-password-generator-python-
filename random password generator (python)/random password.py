# collect user preferences
# - length
# - should contain uppercase
# - should contain special
# - should contain numbers
# get all available characters
# randomly pick characters up to length
# ensure we have at least one of each required character type
# ensure length is valid

import random
import string

def generate_password():
    # --- 1. Collect and validate password length ---
    while True:
        try:
            length_str = input("Enter desired password length (min 8): ").strip()
            length = int(length_str)
            if length < 8:
                print("Password length must be at least 8 characters.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a whole number.")

    # --- 2. Collect character type preferences ---
    include_uppercase = input("Include uppercase letters? (y/n): ").strip().lower() == 'y'
    include_special = input("Include special characters? (y/n): ").strip().lower() == 'y'
    include_digits = input("Include digits? (y/n): ").strip().lower() == 'y'

    # --- 3. Build the character set based on preferences ---
    char_pool = string.ascii_lowercase
    if include_uppercase:
        char_pool += string.ascii_uppercase
    if include_special:
        char_pool += string.punctuation
    if include_digits:
        char_pool += string.digits

    # --- 4. Generate the password ---
    password = []
    guaranteed_chars = []

    # Ensure we have at least one of each required character type
    if include_uppercase:
        guaranteed_chars.append(random.choice(string.ascii_uppercase))
    if include_special:
        guaranteed_chars.append(random.choice(string.punctuation))
    if include_digits:
        guaranteed_chars.append(random.choice(string.digits))

    # Fill the rest of the password length with random characters from the pool
    remaining_length = length - len(guaranteed_chars)
    for _ in range(remaining_length):
        password.append(random.choice(char_pool))

    password.extend(guaranteed_chars)
    random.shuffle(password)

    return "".join(password)

# --- Main execution block ---
if __name__ == "__main__":
    new_password = generate_password()
    print(f"\nYour new password is: {new_password}")