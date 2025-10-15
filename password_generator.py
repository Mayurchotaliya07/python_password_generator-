import string
import random

letters = string.ascii_letters
digits = string.digits
special_char = string.punctuation

combo = letters+digits+special_char

def pass_gen(len):
    password = "".join(random.sample(combo, len))
    return password

print(pass_gen(10))