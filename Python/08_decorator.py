# decorators is nothing but modifiying the functions without changing in main function is called decorators
# we can resuse the functionality is called as decorators


def outer(func):
    def inner():
        print("Before function execution...")
        
        func()

        print("After function execution...")
        
    return inner


@outer
def hello():
    print("Hello maulali")
    
hello()



# Addition function

def outer(func):
    
    def inner(*args,**kwargs):
        
        print("Function Started...")
        
        result = func(*args,**kwargs)
        
        print("Function completed")
        
        return result
    
    return inner

@outer

def add(a,b):
    print(f"Addition is : {a+b}")
    
add(5,12)



# execution of time
import time

def outer(func):
    
    def inner():
        print("Function started...")
        start = time.time()
        func()
        end = time.time()
        
        print(f"Function ended and time : {end-start}")
        
    return inner



@outer

def main():
    time.sleep(2)
    print("Original function...")
    
main()    
    