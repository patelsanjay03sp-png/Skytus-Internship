class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating.")

    def speak(self):
        print(f"{self.name} makes a sound.")

class Dog(Animal):
    def speak(self):
        print(f"{self.name} barks.")

animal = Animal("Pet")
dog = Dog("Buddy")
animal.eat()
animal.speak()
dog.eat()
dog.speak()