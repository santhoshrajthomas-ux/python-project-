import random
import string
import time

print("===================================")
print("      PASSWORD GENERATOR (BEGINNER)")
print("===================================")

print("Welcome to the Password Generator!")
time.sleep(1)

while True:
    length = input("\n Enter password length (minimum 6): ")

    if not length.isdigit():
        print("Please enter numbers only.")
        continue


    length = int(length)

    if length < 6:
        print("Password length must be at least 6.")
        continue

    break

letters = string.ascii_letters      # a-z A-Z
digits = string.digits              # 0-9
symbols = string.punctuation        # !@#$%^&*

all_characters = letters + digits + symbols

password = ""

for i in range(length):
    password += random.choice(all_characters)

print("\nGenerating password...")
time.sleep(1)

print("\n🔑 Your Generated Password:")
print(password)

print("\n-----------------------------------")
print("Keep your password safe 🔐")
print("Have a nice day 😊")
