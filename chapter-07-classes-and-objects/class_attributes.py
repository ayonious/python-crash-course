class Dog:
    species = "dogo"  # Shared by Dog objects unless an instance overrides it.

    def __init__(self, name):
        self.name = name  # Each object has its own name.


rex = Dog("Rex")
luna = Dog("Luna")

print(rex.name, luna.name)        # Rex Luna
print(rex.species, luna.species)  # dogo dogo

# Updating the class attribute changes the value seen by both objects.
Dog.species = "TRex"
print(rex.species, luna.species)  # TRex TRex

# An instance attribute with the same name hides the shared class attribute.
luna.species = "Lunas Own Species"
print(rex.species, luna.species)  # TRex Lunas Own Species
