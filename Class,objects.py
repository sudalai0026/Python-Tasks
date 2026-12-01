#OOP (Classes & Objects) – Python Task 

#1. Rectangle Class 
#Defines a class with methods to calculate area and perimeter. 
#Input: length = 4, breadth = 6 


class cal:
    def __init__(self,area,parameter):
        self.area=area
        self.parameter=parameter

    def area(self):
            return self.area*self.parameter
    def parameter(self):
           return 2*(self.area + self.parameter)

c1=cal(4,6)
print("area=",c1.area);
print("parameter=",c1.parameter);

#Output: Area = 24, Perimeter = 20 

#2. BankAccount Class 
#Simulates deposit and withdrawal using methods. 
#Input: Deposit 1000, Withdraw 200 

class bank:
    def __init__(self):
        self.balance=0
    def deposite(self,amount):
        self.balance=self.balance+amount
    def withdrawal(self,amount):
        self.balance=self.balance-amount
      
    def display(self):
        print("balance =",self.balance)
        
amount=bank()

amount.deposite(1000)
amount.withdrawal(200)
amount.display()
#Output: Balance = 800


#3. Student Class 
#Stores student marks and calculates grade (A/B/C/D). 
#Input: Marks = 82 


class student:

    def __init__(self,mark):
        self.mark=mark
    
    def cal(self):
        if self.mark>=90:
            return "O grade"
        elif self.mark>=80:
            return "A grade"
        elif self.mark>=70:
            return "B grade"
        elif self.mark>=60:
            return "c grade"
        elif self.mark>=50:
            return "D grade"
        elif self.mark<50 and self.mark>0:
            return "Fail"
mark=int(input("Enter the number:"))
s1=student(mark);
print(s1.cal())
#Output: Grade = A 

#4. Employee Salary Class 
#Calculates gross and net salary with tax deduction. 
#Input: Basic Salary = 30000 


class employee:
    def __init__(self,salary):
        self.salary = salary

    def calculate(self):
        tax=self.salary*10/100
        net=self.salary-tax
        return net;

e1=employee(30000)

print(e1.calculate())

#Output: Net Salary = 27000