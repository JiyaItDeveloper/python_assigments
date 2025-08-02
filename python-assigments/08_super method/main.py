#Parent class
class Person:
    def __init__(self,name):
        self.name =name

        #Child class
class Teacher(Person): #inheriting from Person class
    def __init__(self , name ,subject):
        super. __init__(name)
        self.subject =subject
        #display
    def display(self):
            print(f"Name: {self.name} , Subject: {self.subject}")

#Creating Object
if __name__ =="__main__":
    teacher = Teacher("Miss Jiya" ,"Python")
    teacher.display()




