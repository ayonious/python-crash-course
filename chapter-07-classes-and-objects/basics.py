# A class describes the data and behavior its objects will have.
class Dog:
    species = "Animal"  # Class attribute shared by Dog objects.

    def __init__(self, name, age=0):
        self.name = name  # Instance attributes belong to this Dog object.
        self.age = age    # age defaults to 0 if no age is supplied.

    def bark(self):
        return f"{self.name} says woof woof!"

    def aging(self):
        self.age += 1  # Update this object's age by one.

# Calling Dog(...) creates a separate object each time.
rex = Dog("Rex")
luna = Dog("Luna")

print(rex.bark())   # Rex says woof woof!
print(luna.bark())  # Luna says woof woof!
print(luna.age)     # 0: the default age

# Call aging three times to add three years to Luna's age.
for i in range(0, 3):
    luna.aging()

print(luna.age)  # 3
