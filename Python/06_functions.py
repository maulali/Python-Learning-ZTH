# Functions are nothing but block of code which using repeated. repeated code we can define in function and invoke when we need
"""
we some types of arguments methods for define functions 
1. Argument : it is nothing but passed the actual value when we calling
2. Parameter : it is nothing but pass the variable when we declaring functions
3. return : it is return the value from function
4. keyword arguments : will defined the value value of the variable
5. positional arguments : arguements pass according to position
6. default arguments : as argument predied value

"""


def test():
    for i in range(1,6):
        print(i,end=" ")
        
# test()


def test2():
    test()
    
test2()


# Positional arguments
print()
def posi(name,age):
    print(name,age)
    
posi("test",55)


# keyword arguements
def key(name,age):
    print(name,age)
    
key(name="test2",age=44)

# default arguements
def greet(name="Greet"):
    print(name)
    
greet()
greet(name="Testing")


# * args 

def total(*args):
    print(sum(args))
    
total(15,5,20,5)

# **kwargs

def kwarg(**kwargs):
    print(kwargs)
    
kwarg(a='test1',b='test2',c='test3')
    

