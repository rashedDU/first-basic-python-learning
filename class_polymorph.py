class Dog:
    def speak(self):
        return "Woof!"
    
class Cat:
    def speak(self):
        return "Meow!"

class Cow:
    def speak(self):
        return "Moo!"

animal = [Dog(),Cat(),Cow()]

for i in animal:
    print(i.speak())

# dog = Dog()
# cat = Cat()
# cow = Cow()

# def animal_sound(animal):
#     print(animal.speak())

# animal_sound(dog)
# animal_sound(cat)
# animal_sound(cow)