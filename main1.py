#create a class Parrot which should have class variable as Species, and instance variables as name,age. After that create a function displayInformation() to print all the information.
#Now create a method sing which will take song as an input and print the song.
class Parrot:
    species = "Bird"
    def __init__(self,name,age,):
        self.name = name
        self.age = age
    def sing(self,song):
        print(f"{self.name} likes {song}.")
    def displayInformation(self):
        print(f"The name of the parrot is {self.name}, its age is {self.age}.")

object1 = Parrot("Rio",2)
object1.displayInformation()
print(Parrot.species)
object2 = Parrot("Charlie",4)
object2.displayInformation()
object2.sing("test")