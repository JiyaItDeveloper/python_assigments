class  Dog:
    def __init__(self,name,breed):
        self.name =name #instance variable
        self.breed =breed #instance variable
    def  bark(self): #instance method
            print(f"{self.name} says Woof!")

if __name__ == "__main__":
                #Creating Object
                my_dog =Dog("Buddy","Golden Retriever")
                #Calling instance method
                my_dog.bark()
