class Logger:
 def __init__(self):
        print('Logger initialized') # Constructor

 def __del__(self):
    print('Logger destroyed') # Destructor

if __name__ == "__main__":
    log = Logger() # Create an instance of Logger
    # The destructor will be called when the object is deleted or goes out of scope
    del log