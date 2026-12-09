# A dictionary maps keys to values.
ages = {"Mina": 30, "Holy": 25}
ages["Lia"] = 28                        # Adds a new key-value pair.
print(ages["Mina"])                     # 30
print(ages.get("Sam", "not found"))     # not found: get() returns a default instead of an error

for name, age in ages.items():
    print(name, age)  # Mina 30, Holy 25, Lia 28: one per line
