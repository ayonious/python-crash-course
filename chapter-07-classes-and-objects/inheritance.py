class Shape:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Some shape sound"


class Triangle(Shape):
    def speak(self):
        return f"{self.name} says im Triangle!"  # Overrides Shape.speak().


triangle = Triangle("Tria")
print(triangle.name)     # Tria: __init__ is inherited from Shape.
print(triangle.speak())  # Tria says im Triangle!
