class Employee:
    def __init__(self ,name):
        self.name =name

class Department:
    def __init__ (self ,employee):
        self.employee =employee
    def show_employee(self):
            print(f"Employee name: {self.employee.name}")

if __name__ == "__main__":
    #Creating Object
    emp = Employee("Jiya")
    dept = Department(emp)
    dept.show_employee()            

del dept        #Deleting the object
