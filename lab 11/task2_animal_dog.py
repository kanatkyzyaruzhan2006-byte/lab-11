class Animal:
    def speak(self):
        print("This animal makes a sound.")

class Dog(Animal):
    def speak(self):
        print("The dog barks: Woof! Woof!")

animal = Animal()
dog = Dog()

animal.speak()
dog.speak()