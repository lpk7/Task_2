import random
import string


def generate_new_user():

    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = "".join(random.choice(letters) for i in range(length))
        return random_string

    email = f"{generate_random_string(10)}@gmail.com"
    password = generate_random_string(10)
    name = generate_random_string(10)

    payload = {"email": email, "password": password, "name": name}

    return payload


def generate_new_email():
    email = f"{random.randint(1, 9999)}@gmail.com"
    return email


