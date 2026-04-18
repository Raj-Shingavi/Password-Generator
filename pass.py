import secrets
import string

def generate_password(length=12, use_digits=True, use_special=True):
    letters = string.ascii_letters
    digits = string.digits
    special = string.punctuation

    characters = letters

    if use_digits:
        characters += digits
    if use_special:
        characters += special

    if length < 4:
        raise ValueError("Password length should be at least 4")

    # Ensure at least one character from each selected category
    password = [
        secrets.choice(letters)
    ]

    if use_digits:
        password.append(secrets.choice(digits))
    if use_special:
        password.append(secrets.choice(special))

    # Fill remaining length
    for _ in range(length - len(password)):
        password.append(secrets.choice(characters))

    # Shuffle to avoid predictable pattern
    secrets.SystemRandom().shuffle(password)

    return "".join(password)


# Example usage
print(generate_password(length=12))