class Cat:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print(f"I am a cat and my name is {self.name} and I am {self.age} years old.")
    
    def make_sound(self):
        print("Meow!")

class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        print(f"I am a dog and my name is {self.name} and I am {self.age} years old.")
    
    def make_sound(self):
        print("Bark!")

cat1 = Cat("Whiskers", 3)
dog1 = Dog("Buddy", 5)

for pet in [cat1, dog1]:
    pet.make_sound()
    pet.info()