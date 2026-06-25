import random

chars="abcdfeghijklmnopqrstuvwxyz1234567890"
password="gethubpy"

for i in range(8):
    password+=random.choice(chars)

print("password:",password)
