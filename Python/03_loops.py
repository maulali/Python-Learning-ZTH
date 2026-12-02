# Loop in Python is use to repeat a block of code multiple times

"""
We have 2 types of loops 
1. For : when we know the range of loop then we can use for loop
2. While : when we don't know the ending of loop and conditions then we can use While Loop

"""

for i in range(1,10):
    print(i,end=" ")
    
print()

count = 1
while count <=9:
    print(count,end=" ")
    count +=1
    
print()
   
count2 = 1 
while count2 <=5:
    for i in range(1,6):
        print(f"Test {i}")

    print(count2)
    count2 += 1    