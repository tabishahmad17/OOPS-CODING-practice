#Methods and its type 
#1.INSTANCE METHOD/OBJECT METHOD:
#Instance method = a method that belongs to an object and uses self to access that object's data.

class person :
    def __init__(self,name,age):
        self.name= name
        self.age= age

    def findage(self): #self representing the object of the class and it is used to access the instance variables and methods of the class
     return self.age

per = person("tabish",23)
print(per.findage())  # 23



#QUESTION 2
class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Instance method
    def introduce(self): #this is callled default instance becouse we can not call this methoad initilizer method directly we can call it using object of the class
        print("My name is", self.name)
        print("My age is", self.age)


per1 = Person("Tabish", 23)
per2 = Person("Sachin", 29)

per1.introduce()
per2.introduce()
print(per1.name, per1.age)  # Tabish 23


#CLASS METHOD

class Person:
    country = "India"

    def __init__(self, name, age): #constructor/initializer method
        self.name = name
        self.age = age

    @classmethod  # class method decorator 
    def greet(cls):
        print("Hello from", cls.country)
 
    def introduce(self):  #instance method
        print("My name is", self.name)
        print("My age is", self.age)


per1 = Person("Tabish", 23)

per1.greet()  #its a class method so we can call it using object of the class
per1.introduce() # its a instance method so we can call it using object of the class


# 3.STATIC METHOD:
#STATIC METHOD NOT BELONGS TO OBJECT OR CLASS IT IS INDEPENDENT OF CLASS AND OBJECT
class Person:
    country = "India"       # Class variable

    def __init__(self, name, age):
        self.name = name    # Object variable
        self.age = age      # Object variable

    @classmethod
    def greet(cls):
        print("Hello from", cls.country)

    def introduce(self):
        print("My name is", self.name)
        print("My age is", self.age)

    @staticmethod
    def message():
        print("Welcome to the Person class")


per1 = Person("Tabish", 23)

per1.greet()
per1.introduce()
Person.message()