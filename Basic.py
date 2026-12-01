#1. Basic Input / Output & Operators 

#1. Prints a welcome message to the console. 
#Input: (none) 

name="Hello, Python!"
print(name)

#Output: Hello, Python!

#2. Reads two integers and displays their sum. 
#Input: 5 7 

a=int(input("enter the number:"))
b=int(input("enter the number:"))
print(a+b)
#Output: Sum = 12 


#3. Rectangle Area and Perimeter 
#Calculates area and perimeter of a rectangle. 
#Input: Length = 5, Breadth = 3 

length=5
breadth=3
result=length*breadth
n=(2*(length+breadth))
print(result,n)
#Output: Area = 15, Perimeter = 16 


#4. Swaps the values of two numbers. 
#Input: a = 10, b = 20 

a=10
b=20
a,b=b,a
print(a)
print(b)
#Output: a = 20, b = 10 


#5. Computes simple and compound interest. 
#Input: Principal = 1000, Rate = 5, Time = 2 


principle = 1000
Rate = 5
Time =  2

s=(principle*Rate*Time)/100

c=principle*(1+Rate/100)**Time - principle

print(s)
print(c)

#Output: Simple Interest = 100, Compound Interest = 102.5 


#2. Control Statements 


#1. Determines if a number is positive, negative, or zero. 
#Input: -8 


number=int(input("Enter the number: "))

if number>0:
    print("positive number")

elif number<0:
    print("negative number")
#Output: Number is Negative 

#2. Finds the largest among three given numbers. 
#Input: 10 25 15 


a=[10,25,15]
x=max(a)

print(x)
#Output: Largest = 25 


#3. Checks whether a year is leap or not. 
#Input: 2024 

year=2024

if year%4==0:
    print("leap year")
else:
    print("is not leap year") 

#Output: Leap Year 

#4. Generates Fibonacci numbers up to n terms. 
#Input: n = 6 


a=0
b=1

for i in range(6):
    print(a)
    c=a+b
    a=b
    b=c
#Output: 0 1 1 2 3 5
    