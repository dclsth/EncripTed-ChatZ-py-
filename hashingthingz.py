import string
import random

chars = " " + string.punctuation + string.digits + string.ascii_letters
chars = list(chars)
hashed = chars.copy()
random.shuffle(hashed)



first = input("Enter Your Message: ")
encripted = ""

for letter in first:
    index = chars.index(letter)
    encripted += hashed[index]
print(f"Your Chat: {first}")
print(f"Encripted Chat: {encripted}")

second = input("Enter Your Encripted Chat: ")
asli = "" 

for letter1 in second:
    index = hashed.index(letter1)
    asli += chars[index]
print(f"Your Real Chat: {asli}")