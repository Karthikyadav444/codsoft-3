# Task 3: Password Generator

import random
import string

print("--- Password Generator ---")
length = int(input("Enter password length: "))

# Character set: letters + digits + punctuation
characters = string.ascii_letters + string.digits + string.punctuation

password = ''.join(random.choice(characters) for _ in range(length))

print("Generated Password:", password)
