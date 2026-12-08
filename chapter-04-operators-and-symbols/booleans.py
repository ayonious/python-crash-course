# Comparisons return True or False
age = 40
print(age >= 18)                  # True
print(age < 30)                   # False

# Combine conditions
print(age >= 18 and age < 30)     # False: both must be true
print(age == 40 or age == 21)     # True: at least one must be true
print(not age < 18)               # True: not reverses the result
print(True == 1)                  # True: bool is a numeric type in Python

# Empty strings are false in conditions; non-empty strings are true
has_ticket = True
name = "Ani"
print(has_ticket and name != "")  # True
print(bool(""), bool("hello"))  # False True
