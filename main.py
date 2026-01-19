class Student1:
    def __init__(self,name,age,grade):
        self.name = name
        self.age = age
        self.grade = grade
    def displayInformation(self):
        print(f"My name is {self.name}, my age is {self.age} and I study in {self.grade}")

object1= Student1("Krisha",18,"Semester 2")
object1.displayInformation()
object2= Student1("Riya",20,"Semester 4")
object2.displayInformation()