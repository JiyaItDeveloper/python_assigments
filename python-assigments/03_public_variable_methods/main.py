class Car:
    #public variable
    def __init__(self ,brand):
        self.brand =brand

        #public method
    def start(self):
            print(f"{self.brand} is starting...")

if __name__ == "__main__":
 my_car =Car('Toyoto')
print(my_car.brand)
my_car.start()