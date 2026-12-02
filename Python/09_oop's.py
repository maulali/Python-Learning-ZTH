# OOP'S : it is a important concept of programming language we can reuse the code. it have 4  pillers
"""
1. Inheritance : it is nothing but inherite the property from one class to another class
    * single level inheritance : inherite property from parent class
    * multi level inheritance : Gparent - parent - child
    * multiple inheritance : multiple parents -childs
    * hirarchy inheritance : single parent - multiple childs
    * hybrid inheritance : parent - 2 chile - child
    * dimond inheritance : single parent - 2 child - child
    
    
"""

# single level inheritance

class a :
    print("parent class")
    
class b(a):
    print("child class")
    
    
# multi level inheritance

class test1:
    print("test1")
class test2(test1):
    print("test2 ")
class test3(test2):
    print("test3 ")
    
# multiple inheritance

class demo1:
    print("demo1")
class demo2:
    print("demo2")
class demo3(demo1,demo2):
    print("demo3")
    
    

    
    
    
# polimorphism : same method but different class is called as Polymorphism

class dog:
    def sound(self):
        print("boww")
class cat:
    def sound(self):
        print("meuuuu")
        
a = dog()
b = cat()

a.sound()
b.sound()

class test:
    
    def __init__(self):
        print("This is my constructor")

test()

     
  
