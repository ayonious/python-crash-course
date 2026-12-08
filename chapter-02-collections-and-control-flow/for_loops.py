languages = ["Python", "Java", "Go", "JavaScript"]
for language in languages:
    print(language)

# range stops just before the second argument.
for attempt in range(1, 4):
    print(f"Attempt {attempt}")

scores = {"Hieu": 8, "Sam": 10}
for name, score in scores.items():
    print(f"{name}: {score}")

letters = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K"]
for i in range(8, 11):
    print(f"letters[{i}] = {letters[i]}")

# Index 1 is the second item. A step of 2 skips one item each time.
for i in range(1, len(letters), 2):
    print(f"letters[{i}] = {letters[i]}")

for i in range(len(letters) - 1, -1, -1):
    print(f"letters[{i}] = {letters[i]}")

for i in range(0 , len(letters), 1):
    print(f"letters[{i}] = {letters[i]}")