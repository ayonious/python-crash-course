# A dictionary maps keys to values.
ages = {"Mina": 30, "Holy": 25}
ages["Lia"] = 28
print(ages["Mina"])                     # 30
print(ages.get("Sam", "not found"))     # not found

for name, age in ages.items():
    print(name, age)
