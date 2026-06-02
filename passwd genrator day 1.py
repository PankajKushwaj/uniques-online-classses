import random

uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
lowercase = "abcdefghijklmnopqrstuvwxyz"
numbers = "0123456789"

allowed_chars = uppercase + lowercase + numbers

length = int(input("Enter password length: "))

password = ""

for i in range(length):
    random_char = random.choice(allowed_chars)
    password += random_char

print("Generated Password:", password)