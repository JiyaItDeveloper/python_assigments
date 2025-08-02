class TemperatureConverter():

    @staticmethod
    def celsius_to_farenheit(c):
        return(c*9/5)+32
    
if __name__ =="__main__":
    print("Farenheit:", TemperatureConverter.celsius_to_farenheit(0))  
    print("Farenheit:", TemperatureConverter.celsius_to_farenheit(100))    
