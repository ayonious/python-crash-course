def average(scores: list[float]) -> float:
    return sum(scores) / len(scores)

def find_age(ages: dict[str, int], name: str) -> int | None:
    return ages.get(name)

print(average([80.0, 90.0]))  # 85.0
print(find_age({"Mina": 30}, "Mina"))  # 30
print(find_age({"Mina": 30}, "Sam"))  # None
