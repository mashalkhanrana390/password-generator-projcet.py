import random

chars="rugr"
password="khan3456"

for i in range(8):
    password+=random.choice(chars)

print("password:",password)