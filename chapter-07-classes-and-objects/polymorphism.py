class Dog:
    def speak(self):
        return "Bark!"

class Cat:
    def speak(self):
        return "Miu!"

def make_it_talk(animal):
    print(animal.speak())  # Duck typing: any object with a speak() method works.

make_it_talk(Dog())  # Bark!
make_it_talk(Cat())  # Miu!
