
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks =marks

    def display(self):
            print(f"Name:{self.name}, Marks:{self.marks}")
if __name__ == "__main__":
    student1 = Student('Jiya',95)
student2 = Student('Aarav',90)
student1.display()
student2.display()


                
        