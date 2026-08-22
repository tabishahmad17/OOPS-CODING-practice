#ABSTACTION 
from abc import ABC, abstractmethod


# Abstract class
class Vehicle(ABC):

    # Every child must implement start()
    @abstractmethod
    def start(self):
        pass


# Child class
class Car(Vehicle):

    # Car provides its own implementation
    def start(self):
        print("Car starts with engine")


# Create Car object
car = Car()

# Call Car's start()
car.start()

# Create an abstract class Animal using ABC.
from abc import ABC ,abstractmethod 

class Animal(ABC):
    pass 

# Create an abstract method sound() using @abstractmethod.
from abc import ABC,abstractmethod
class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass
# Create a child class Dog that inherits from Animal.

class Dog(Animal):
    def sound (self):
        print ("DOg barks")


dog = Dog()
dog.sound()


# QUESTION 2
"""
QUESTION 2
Create an abstract class Vehicle using ABC with an abstract method start().
Create a child class Car that inherits from Vehicle and implements start().
The start() method should print "Car starts".
Create a Car object and call start().
"""
from abc import ABC ,abstractmethod 
class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

class Car(Vehicle):
    def start(self):
        print("Car starts")

c=Car()
c.start()

"""
QUESTION 3
Create an abstract class Animal using ABC with an abstract method sound().
Create two child classes Dog and Cat that inherit from Animal and implement sound().
Dog should print "Dog barks" and Cat should print "Cat meows".
Create objects of Dog and Cat and call sound() for both.
"""

from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass

class DOG(Animal):
    def sound(self):
        print("Dog barks")


class Cat(Animal):
    def sound(self):
        print("cat meows")


d=  DOG()
c =Cat()
d.sound()
c.sound()

"""
QUESTION 4
Create an abstract class Vehicle using ABC with n abstract method start().
Create a child class Car that inherits from Vehicle and implements start().
Create a Car object and call start().
Also try to create an object of Vehicle and observe what happens.
"""
from abc import ABC,abstractmethod
class vehicle(ABC):
    @abstractmethod
    def start (self):
        pass 

class Car(vehicle):
    def start(self):
        print("Car starts")

c= Car()
c.start()

#TRY to create an object of Vehicle and observe what happens.
#v= vehicle()  # This will raise an error because you cannot instantiate an abstract class

"""
QUESTION 5
Create an abstract class Animal using ABC with an abstract method sound().
Inside the parent sound() method, print "Some animal sound".

Create a child class Dog that inherits from Animal and overrides sound().
First print "Dog barks", then use super() to call the parent's sound() method.

Create a Dog object and call sound().

Expected output:
Dog barks
Some animal sound
"""

from abc import ABC,abstractmethod
class Animal(ABC):
    @abstractmethod
    def sound (self):
        print("some animal can sound")

class dog(Animal):
    def sound(self):
        print("dog barks")
        super().sound()  # Call the parent class's sound() method

d=dog()
d.sound()

"""
QUESTION 6
Create an abstract class Vehicle using ABC with an abstract method start().
Add a constructor that accepts brand and store it using self.brand.

Create a child class Car that inherits from Vehicle and implements start().
The start() method should print "Car is starting".

Create a Car object with the brand "Toyota".
Print the brand and call start().
"""
from abc import ABC,abstractmethod
class vehicle(ABC):
    def __init__(self,brand):
        self.brand = brand
    @abstractmethod
    def start(self):
        pass

class Car(vehicle):
    def start(self):
        print("Car is starting")


c=Car("Toyota")

print(c.brand)
c.start()

"""
QUESTION 7
Create an abstract class Shape using ABC with an abstract method area().
Create a child class Rectangle that inherits from Shape.
The Rectangle constructor should accept length and width and store them using self.
Implement area() to return length * width.
Create a Rectangle object with length 10 and width 5.
Call area() and print the result.
"""
from abc import ABC,abstractmethod
class shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Rectangle(shape):
    def __init__(self,length,width):
        self.length= length
        self.width =width
    def area(self):
        return self.length * self.width 

e= Rectangle(10,5)
print(e.area())

"""
QUESTION 8
Create an abstract class Employee using ABC with a constructor that accepts name and stores it using self.name.
Create an abstract method work() using @abstractmethod.
Create child classes Developer and Designer that inherit from Employee and implement work().
Developer should print "Developer writes code".
Designer should print "Designer creates designs".
Create one object of each, print their names, and call work() for both.
"""
from abc import ABC,abstractmethod
class employee(ABC):
    def __init__(self,name):
        self.name = name 
        @abstractmethod
        def work(self):
            pass 
class developer(employee):
    def work(self):
        print("Developer writes code")

class designer(employee):
    def work(self):
        print("Designer creates designs")


d=developer("tabish")
print(d.name)
d.work()
d=designer("vishal")
print(d.name)
d.work()

"""
QUESTION 1
Create a system where every employee must have a work() behavior.
Create Developer and Designer employees with their own work behavior.
Create objects of both and test their work().
"""
from abc import ABC,abstracmethod 

@abstractmethod
class employee(ABC):
    def work(self):
        pass


class developer(employee):
    def work(self):
        print("Developer writes code")

class designer(employee):
    def work(self):
        print("Designer creates designs")

d=developer()
d.work()    
d=designer()
d.work()

"""
QUESTION 2
Create a payment system with an abstract pay() behavior.
Create CreditCard and UPI payment types that implement pay() differently.
Create objects of both and test their pay() methods.
"""

from abc import ABC ,abstractmethod
@abstractmethod 
class system(ABC):
    def pay(self):
        pass

class Creditcard(system):
    def pay(self):
        print("paying with credit card")

class UPI(system):
    def pay(self):
        print("paying with UPI")

c=Creditcard()
c.pay()
u=UPI()
u.pay()