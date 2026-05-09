#string 
print("Hello world!")
print('this is my first program')

# Declare, Set a Value, and Print Variables
myint=200
print(myint)
#Perform Simple Arithmetic Operations
a=20
b=a*100
print(b)
#Execute Conditional Statements
myval=8
if myval>0:
    print('It is a positive number')
else:
    print('It is a negative')

#Declare and Print an Array Using a For-Loop
myarray=[20,10,44,928,200]
for x in myarray:
    print(x)

#Execute a Break Statement using a For-Loop 
shopping_list=['bread', 'water', 'chips','candy','soda']
for item in shopping_list:
    print(item)
    if item == 'chips':
        break

#Declare and Print a Variable Using a While-Loop
counter=60
while counter<90:
    print(counter)
    counter +=5


#Execute a Break Statement using a While-Loop
myval=45
while myval>90:
    print(myval)
    if myval>80:
        break
    myval +=8
