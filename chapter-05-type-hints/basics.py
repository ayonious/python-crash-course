# Hints explain expected types; Python does not enforce them by default.
name: str = "Annie"
age: int = 30


def greeting(person: str) -> str:
    return f"Hello, {person}!"


def is_adult(years: int) -> bool:
    return years >= 18


print(greeting(name))  # Hello, Mina!
print(is_adult(age))   # True
