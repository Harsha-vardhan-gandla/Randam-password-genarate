import random
import string


def generate_password(length):

    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation

    all_characters = lower + upper + digits + symbols

    password = []

    password.append(random.choice(lower))
    password.append(random.choice(upper))
    password.append(random.choice(digits))
    password.append(random.choice(symbols))

    for i in range(length - 4):
        password.append(random.choice(all_characters))

    random.shuffle(password)

    return "".join(password)


print("=" * 45)
print("      RANDOM PASSWORD GENERATOR")
print("=" * 45)

length = int(input("Enter password length (Minimum 4): "))

if length < 4:
    print("Password length must be at least 4.")
else:
    password = generate_password(length)
    print("\nGenerated Password:")
    print(password)