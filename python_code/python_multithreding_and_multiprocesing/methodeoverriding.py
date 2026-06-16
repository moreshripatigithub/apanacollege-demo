class animal:
    def sound(self):
        print("Animal makes a sound")

class dog(animal):
    def sound(self):
        print("Dog barks")

class cat(animal):
    def sound(self):
        print("Cat meows")

a = animal()
d = dog()   
c = cat()

a.sound()  # Output: Animal makes a sound
d.sound()  # Output: Dog barks  
c.sound()  # Output: Cat meows

# create a function to call the sound method of the objects
def make_sound(animal):
    animal.sound()

make_sound(a)  # Output: Animal makes a sound
make_sound(d)  # Output: Dog barks
make_sound(c)  # Output: Cat meows