import random
import string



def generate_password(
    length=16,
    uppercase=True,
    digits=True,
    symbols=True
):


    characters = string.ascii_lowercase



    if uppercase:

        characters += string.ascii_uppercase



    if digits:

        characters += string.digits



    if symbols:

        characters += "!@#$%^&*()-_=+"




    password = "".join(

        random.choice(characters)

        for _ in range(length)

    )



    return password