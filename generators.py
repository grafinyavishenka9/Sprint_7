from faker import Faker


def generate_courier_credentials():
    fake = Faker()
    return {
        "login": fake.user_name(),
        "password": fake.password(),
        "firstName": fake.first_name()
        }
