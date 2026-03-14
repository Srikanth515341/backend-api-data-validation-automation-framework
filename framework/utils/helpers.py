import random
import string


class Helpers:

    @staticmethod
    def generate_random_id():
        return random.randint(1000, 999999)

    @staticmethod
    def generate_random_string(length=8):
        return ''.join(random.choices(string.ascii_letters, k=length))