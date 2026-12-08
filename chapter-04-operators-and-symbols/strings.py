# Joining and repeating strings
first = "Py"
language = first + "thanos"
print(language)                # Pythanos
print("ha" * 3)                 # hahaha
print("age: " + str(3))         # age: 3

# Getting characters and parts of a string
print(language[0])             # P: indexing starts at zero
print(language[1:4])           # yth: includes start, excludes end

# Comparing and searching strings
print("py" in language.lower()) # True
print("Python" == language)     # False
print("ha" < "hello")          # True: character order
