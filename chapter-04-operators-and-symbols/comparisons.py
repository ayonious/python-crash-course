# A single = assigns; == compares values
color = "red"
print(color == "blue")  # False
print(color != "whie") # True

# Other comparisons: <, <=, >, >=
print(3 < 5)             # True
print(3 <= 3)            # True
print(5 > 3)             # True
print(5 >= 6)            # False

# in checks membership; is checks object identity
print("Py" in "Python")  # True
numbers = [1, 2, 3]
same_numbers = numbers
print(numbers is same_numbers)        # True: same list
print([1, 2, 3] == [1, 2, 3])          # True: equal contents
print([1, 2, 3] is [1, 2, 3])          # False: separate lists
