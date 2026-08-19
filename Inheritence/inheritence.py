# INHERITANCE 
# DOG IS-A ANIMAL → So inheritance is used  
# PARENT CLASS 
class ANIMAL: 
 
    # Constructor of parent class 
    def __init__(self, name): 
        self.name = name          # Store animal name 
 
 
    # Method of ANIMAL 
    def eat(self): 
        print(self.name + " ANIMAL is eating") 
 
 
# CHILD CLASS 
# DOG inherits ANIMAL 
# Therefore DOG can use ANIMAL's methods 
class DOG(ANIMAL): 
 
    # Constructor of child class 
    def __init__(self, name, type): 
 
        # Call the parent class constructor 
        # This sets self.name = name 
        ANIMAL.__init__(self, name)  #HERE WE ALSO USE SUPER() KEYWORD TO CALL THE PARENT CLASS CONSTRUCTOR. super().__init__(name) WOULD ALSO WORK.
        #super().__init__(name)    both work 
 
        # DOG's own property 
        self.type = type 
 
 
# Create DOG object 
# name = "dog" 
# type = "bruno" 
dog = DOG("dog", "bruno") 
 
 
# DOG does not have eat() 
# But DOG inherited eat() from ANIMAL 
dog.eat() 
 
 
# Access DOG object's properties 
# dog.name → "dog" 
# dog.type → "bruno" 
print(dog.name + " is a " + dog.type)


#SUPER KEYWORD
#super() is used by the child class to access something from its parent class.
class parent:

    # Class variable of the parent
    property = 90


class child(parent):

    # Child has its own property
    # This is different from parent.property
    property = 80

    def display(self):

        # self → current object (obj)
        # Since obj is a child object,
        # self.property refers to child.property
        print("child class property", self.property)

        # super() → parent class
        # super().property → parent.property
        print("parent class property", super().property)


# Create a child object
obj = child()

# Call the display method
obj.display()


# QUESTION 1
# Create a parent class Animal with a method eat().
# The eat() method should print "Animal is eating".
# Create a child class Dog that inherits from Animal.
# Create a Dog object and call the eat() method.
class Animal :


    def eat(self):
        print("Animal is eating")

class DOG(Animal):
    pass 


dog=DOG() # Create a Dog object
dog.eat() # Call the eat() method


# QUESTION 2
# Create a parent class Animal with a constructor that accepts name.
# Store the name using self.name.
# Create a child class Dog that inherits from Animal.
# Create a Dog object with the name "Bruno".
# Print the dog's name.

class ANIMAL:
    def __init__(self,name):
        self.name = name 


class DOG(ANIMAL):
    pass 

dog=DOG("Bruno") # Create a Dog object with the name "Bruno"
print(dog.name) # Print the dog's name



# QUESTION 3
# Create a parent class Animal with a constructor that accepts name.
# Create a child class Dog that inherits from Animal.
# The Dog constructor should accept name and breed.
# Use the parent constructor to store the name.
# Store breed as a property of Dog.
# Create a Dog object with "Bruno" and "Labrador".
# Print both name and breed.

class Animal :
    def __init__(self,name):
        self.name=name 


class Dog(Animal):
    def __init__(self,name,type):
        super().__init__(name) # Call the parent constructor to store name
        self.type =type # Store breed as a property of Dog

dog=Dog("Bruno","Labrador")
print(dog.name) # Print the dog's name
print(dog.type) # Print the dog's breed


# QUESTION 5
# Create a parent class Animal with a method sound().
# The sound() method should print "Animal makes a sound".
# Create a child class Dog that inherits from Animal.
# Override the sound() method in Dog.
# The Dog sound() method should print "Dog barks".
# Create a Dog object and call sound().
class Animal:
    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):
    def sound(self):
        print("Dog barks")


dog=Dog() # Create a Dog object
dog.sound() # Call the sound() method   

# QUESTION 6
# Create a parent class Animal with a method sound().
# The sound() method should print "Animal makes a sound".
# Create a child class Dog that inherits from Animal.
# Override the sound() method in Dog.
# First print "Dog barks".
# Then use super() to call the parent's sound() method.
# Create a Dog object and call sound().


class Animal:
    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):
    def sound(self):
        print("Dog barks")
        super().sound() # Call the parent's sound() method the only diffrence in both questions is that in question 5 we only print the dog barks 
                        #but in question 6 we also call the parent class method using super() to print the parent class sound() method.

dog=Dog() # Create a Dog object
dog.sound() # Call the sound() method


# QUESTION 7
# Create a parent class Parent with a class variable property = 90.
# Create a child class Child that inherits from Paren
# Give Child its own class variable property = 80.
# Create a display() method inside Child.
# Use self.property to print the child's property.
# Use super().property to print the parent's property.
# Create a Child object and call display().
class Parent:
    property = 90 # Class variable of the parent    

class child(Parent):
    property = 80 # Child has its own property

    def display(self):
        print("child class property:", self.property)
        print("parent class propert:",super().property) #super() is used by the child class to access something from its parent class.

obj=child() # Create a child object
obj.display() # Call the display method


# QUESTION 8
# Create a parent class Calculator with an add(a, b) method.
# The method should return a + b.
# Create a child class AdvancedCalculator that inherits from Calculator.
# Override the add() method in AdvancedCalculator.
# Inside the child method, use super().add(a, b).
# Print the result of adding 10 and 20.

class Calculator:
    def add(self,a,b):
        return a+b # The method should return a + b

class AdvancedCalculator(Calculator):
    def add(self,a,b):
        return super().add(a,b) # Inside the child method, use super().add(a, b).


add=AdvancedCalculator() # Create an object of AdvancedCalculator
result=add.add(10,20) # Call the add method with 10 and 20
print(result) # Print the result of adding 10 and 20


# QUESTION 9
# Create a parent class Person with a method introduce().
# The method should print "I am a person".
# Create a child class Student that inherits from Person.
# Override the introduce() method.
# The child method should first print "I am a student".
# Then use super() to call the parent's introduce() method.
# Create a Student object and call introduce().
class person :
    def introduce(self):
        print("i am a person") # The method should print "I am a person"

class Student(person):
    def introduce(self):
        print("i am student") # The child method should first print "I am a student"
        super().introduce() # Then use super() to call the parent's introduce() method.

student=Student() # Create a Student object
student.introduce() # Call introduce()  