from faker import Faker

faker = Faker()

def generate_project_name() -> str:
    return f"{faker.word().capitalize()}"
