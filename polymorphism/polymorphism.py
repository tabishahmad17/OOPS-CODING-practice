class Animal :
    def eat(self):
       print("Animal is eating")

class Dog(Animal):
    def eat(self):
        print("Dog Animal is eating") #method overriding


class Cat(Animal):
    def eat(self):
        print("Cat is eating") #method overriding



e= Animal()
d= Dog()
c= Cat()

c.eat()
d.eat()
e.eat()
#THIS IS POLYMORPHISM USING INHERTIENCE HERE POLYMORPHISM IS DONE USING METHOD OVERRIDING. THE SAME METHOD NAME IS USED IN PARENT CLASS AND CHILD CLASS BUT THE IMPLEMENTATION IS DIFFERENT.
"""ALWAYS REMEBER 
Same method → different objects → different behavior is called polymorphism. In this example, the eat() method is defined in the parent class Animal and overridden in the child classes Dog and Cat. When we call the eat() method on different objects (e, d, c), it exhibits different behavior based on the object type, demonstrating polymorphism through method overriding.
"""

"""
QUESTION 1

Create Dog and Cat classes.
Both classes should have a sound() method.
Dog should print "Dog barks".
Cat should print "Cat meows".
Create objects of both classes.
Call sound() for both objects.
"""
class Dog:
    def sound(self):
        print("dog barks")

class Cat:
    def sound(self):
        print("cat meows")

d= Dog()
c= Cat()

d.sound()
c.sound()

"""
QUESTION 2

Create a parent Animal class.

Create Dog and Cat classes that inherit from Animal.

Both classes should have their own sound() behavior.

Create objects of Dog and Cat.

Call sound() using the same method call.
"""
class Animal:
    def sound(self):
        print("Animal makes sound")

class Cat(Animal):
    def sound(self):
        print("cat meows")

class Dog(Animal):
    def sound(self):
        print("dog barks")

a=Animal()
d= Dog()
c=Cat()

a.sound()
d.sound()
c.sound()

"""
QUESTION 3

Create CreditCard and UPI classes.

Both classes should have a pay() method.

CreditCard should print "Paid using Credit Card".

UPI should print "Paid using UPI".

Create objects of both classes.

Process both payments using the same method call.
"""
class CreaditCard:
    def pay(self):
        print("paid using credit card")

class Upi:
    def pay(self):
        print("paid using upi")

c= CreaditCard()
u= Upi()
c.pay()
u.pay()
"""
QUESTION 4

Create Car and Bike classes.

Both classes should have a start() method.

Car should print "Car starts".

Bike should print "Bike starts".

Create objects of both classes.

Call start() for both objects.
"""

class Car:
    def start(self):
        print("car starts")
class Bike:
    def start(self):
        print("bike starts")

c= Car()
b= Bike()
c.start()
b.start()

"""
QUESTION 5

Create Developer and Designer classes.

Both classes should have a work() method.

Developer should print "Developer writes code".

Designer should print "Designer creates designs".

Store both objects in a list.

Call work() for each object using the same method call.
"""
class developer :
    def work (self):
        print("developer writes code")

class Designer:
    def work (self):
        print("designer creates designs")


d = developer()
des =Designer()

d.work()
des.work()

"""
QUESTION 1

Create different food classes such as Pizza, Burger, and Pasta.

Each food should have a prepare() behavior.

Pizza, Burger, and Pasta should prepare themselves differently.

Create different food objects.

Use the same prepare() call to prepare every food item. 
"""
class Pizza:
    def prepare (self):
        print("pizza is prepared")
class Burger:
    def prepare(self):
        print("burger is prepared")

class pasta:
    def prepare(self):
        print("pasta is prepared")

p=Pizza()
b=Burger()
pa=pasta()
p.prepare()
b.prepare()
pa.prepare()