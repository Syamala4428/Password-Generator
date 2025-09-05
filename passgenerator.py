import random
import string

def generate_password(length=12):
    # Characters to choose from
    characters = string.ascii_letters + string.digits + string.punctuation

    # Randomly pick characters
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

# Ask user for password length
try:
    length = int(input("Enter the desired password length: "))
    if length < 4:
        print("Password length should be at least 4 characters.")
    else:
        print("Generated Password:", generate_password(length))
except ValueError:
    print("Please enter a valid number.")
