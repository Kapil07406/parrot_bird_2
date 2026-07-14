# Parrot Bird - II

class Parrot:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def speak(self):
        print(self.name, "says Hello!")

bird1 = Parrot("Mithu", 2)
bird2 = Parrot("Titu", 3)

print("Bird 1")
print("Name:", bird1.name)
print("Age:", bird1.age)
bird1.speak()

print("\nBird 2")
print("Name:", bird2.name)
print("Age:", bird2.age)
bird2.speak()