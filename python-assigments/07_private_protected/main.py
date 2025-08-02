class Employee:
    def __init__(self ,name ,salary ,ssn): #ssn social security number
        self.name=name #public variable
        self._salary=salary #protected variable using single underscore
        self.__ssn=ssn #private variable
if __name__ == "__main__":
    emp =Employee('Jiya',5000,'123-456-789')
    print('Public variable:',emp.name) #accessing public variable
    print('Protected variable:',emp._salary) #accessing protected variable
    try:
      print('Private variable:',emp.__ssn)
    except AttributeError: # accessing private variable using name mangling
     print("Private variable cannot be accessed directly __ssn.")