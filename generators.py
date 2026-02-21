import random

def generate_email():
    number = random.randint(100, 999)
    return f"eva_test_17_{number}@yandex.ru"

def generate_password():
    number = random.randint(100000, 999999)
    return f"pass{number}"