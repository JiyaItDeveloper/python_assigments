def log_function_call(func):
    def wrapper():
        print("Funtion is being called")
        func()
    return wrapper
    
@log_function_call
def say_hello():
    print("Hello!")

if __name__ == "__main__" :
 say_hello()       