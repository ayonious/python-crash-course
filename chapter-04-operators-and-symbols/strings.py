# Joining and repeating strings
first = "Py"
language = first + "thanos"
print(language)                # Pythanos
print("ha" * 3)                 # hahaha
print("age: " + str(3))         # age: 3

# Getting characters and parts of a string: text[start:end:step]
# start is included, end is excluded, step is how many characters to jump
print(language[0])             # P: indexing starts at zero
print(language[1:4])           # yth: from index 1 up to (not including) 4
print(language[-1])            # s: negative index counts from the end
print(language[::])            # Pythanos: no start, end or step gives the whole string
print(language[:])             # Pythanos: same as above
print(language[:3])            # Pyt: no start means from the beginning
print(language[3:])            # hanos: no end means to the end
print(language[-3:])           # nos: last three characters
print(language[::2])           # Ptao: step 2 takes every second character
print(language[1:7:2])         # yhn: from index 1 to 6, taking every second character
print(language[::-1])          # sonahtyP: step -1 walks backwards, so it reverses the string

# Copying strings: strings are immutable, so a plain assignment is a safe copy
copy = language
copy = copy + "!"              # builds a new string; language is unchanged
print(language, copy)          # Pythanos Pythanos!
print(language[:])             # Pythanos: slicing everything also gives a copy
print(str(language))           # Pythanos: str() works too

# Comparing and searching strings
print("py" in language.lower()) # True
print("Python" == language)     # False
print("ha" < "hello")          # True: character order
