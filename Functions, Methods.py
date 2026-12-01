# Functions / Methods – Python Task Questions 

#1. Factorial Using Function 
#Returns factorial of a number using a function. 
#Input: 5 


def digit():
    num=int(input("Enter number: ")) 

    sum=1

    for i in range(1,num+1):
        sum=sum*i
    print(sum)

digit()  

#Output: 120 

#2. Prime Number Using Function 
#Checks whether a number is prime. 
#Input: 7 

def prime(n):
    if n <= 1:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


if prime(7):
    print("prime")
else:
    print("not prime")

#Output: Prime 


#3. GCD of Two Numbers 
#Finds the greatest common divisor (HCF) using a function. 
#Input: 12 18 

 
def gcd(a,b):
    g=1
    for i in range(g,min(a,b)):
        if a%i==0 and b%i==0:
            g=i
    return g
result = gcd(12, 18)
print("GCD =", result)

#Output: GCD = 6


#4. Function Overloading for Addition (Python Version) 
#Since Python does not support overloading directly, write one add() function that handles 
#both 2 and 3 numbers. 
#Input: 2 3 and 2 3 4 


def add(*args):
    return sum(args)

sum1=add(2,3)
sum2=add(2,3,4,5)

print("sum1=",sum1)
print("sum2=",sum2)

#Output: Sum1 = 5, Sum2 = 9 


#5. Recursive Fibonacci Function 
#Returns the nth Fibonacci number using recursion. 
#Input: n = 6 



def count(n):
    if n==1:
        return 0
    if n==2:
        return 1

    return count(n-1)+count(n-2)

result=count(6)
print( "fibanacci with recursive :",result)
#Output: 5 


