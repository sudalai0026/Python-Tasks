               #Inheritance, Polymorphism & Abstraction 


#1. Single Inheritance Example 
#Description: Student inherits attributes from Person. 
#Input: Name = John, Roll = 5 


class person:
    def __init__(self,name):
        self.name=name

class student(person):
    def __init__(self,name,roll):
        super().__init__(name)
        self.roll=roll

    def display(self):
        print("name:",self.name)
        print("roll:",self.roll)
s1=student("arun",30)
s1.display()

#Output: Name: John, Roll: 5

#2. Multilevel Inheritance Example 
#Description: Dog inherits from Mammal → Animal. 
#Input: None 


class animal:
    def __init__(self):
        print("dog", end=" ")

class mammal(animal):

    def __init__(self):
        super().__init__()
        print("is an mammal")

class dog(mammal):
    def __init__(self):
        super().__init__()

d1=dog()

#Output: Dog is an animal

#3. Method Overriding Example 
#Description: Subclass overrides parent class method. 
#Input: None 


class parent:
    def display(self):
        print("this is that")
class child(parent):
    def display(self):
        print("that is over")
d1=child()
d1.display()

#Output: This is overridden method 

#4. Abstract Class Example (Shape) 
#Description: Abstract class defines area(), subclasses implement it. 
#Input: Radius = 5 


from abc import ABC, abstractmethod

class shape(ABC):
    @abstractmethod
    def area(self):
        pass

class circle(shape):
    def area(self,radius):
        return 3.14*radius*radius
s1=circle()
print("area of circle=",s1.area(5))

#Output: Area of Circle = 78.5 

#5. Interface Example (Playable) 
#(Python uses abstract base classes to mimic interfaces) 
#Description: Class implements a play() method. 
#Input: None 


from abc import ABC, abstractmethod

class playable(ABC):
    @abstractmethod
    def play(self):
        pass

class music(playable):
    def play(self):
        print("playing music...")
m1=music()
m1.play()

#Output: Playing music..

