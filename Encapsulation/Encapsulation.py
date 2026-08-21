# Encapsulation
from unicodedata import name


class Person:

    def __init__(self, name, car):
        self.__name = name      # Private attribute
        self.__car = car        # Private attribute

    # Getter method → gets/reads the private name
    def getname(self):
        return self.__name

    # Setter method → changes/sets the private name
    def setname(self, name):
        self.__name = name

    # Getter method → gets/reads the private car
    def getcar(self):
        return self.__car

    # Setter method → changes/sets the private car
    def setcar(self, car):
        self.__car = car


per = Person("Tabish", "Toyota")

# Getter → getting private values
print(per.getname())
print(per.getcar())

# Setter → changing private values
per.setname("Ramish")
per.setcar("BMW")

# Check the updated values using getters
print(per.getname())
print(per.getcar())

#QUESTION 1 ONLY GETTER 
class BANKACCOUNT :
    def __init__(self,balance):
        self.__balance = balance


    def debit(self,amount):
        if amount <= self.__balance: 
            self.__balance -= amount #self.__balance = self.__balance - amount 
            print(f"Debited {amount}.new balanceis {self.__balance}")

    def getbalance(self):
        return self.__balance   

pr = BANKACCOUNT(1000)
print("Initial balance:", pr.getbalance())
print("Debiting 500...")
pr.debit(500)


# ONLY SETTER METHOAD 
class person :
    def __init__(self,name,age):
        self.__name= name 
        self.__age = age 

    def setname(self,name):
        self.__name = name 
    def setage(self,age):
        self.__age= age 
    
    def getname(self):
        return self.__name

    def getage(self):
        return self.__age


per = person("tabish",23)
per.setname("ramish")
per.setage(24)
print(per.getname())
print(per.getage())


#SOME QUESTION USING ENCAPSULATION
#Create a Person class with a private attribute __name. Create an object with the name "Tabish"
class person:
    def __init__(self, name):
        self.__name = name  # Private attribute

    def getname(self):
        return self.__name  # Getter method to access private attribute


per = person("tabish")  # Create object of Person class

print(per.getname())  # Access private attribute using getter method


#QUESTION 2
#Create a Person class with private __name and __age. Add a getter for name
class person:
    def __init__(self, name, age):
        self.__name = name  # Private attribute to store name
        self.__age = age    # Private attribute to store age

    def getname(self):
        return self.__name  # Getter method to access private name

    def getage(self):
        return self.__age   # Getter method to access private age


per = person("tabish", 67)  # Create object and pass name and age

print(per.getname())  # Access private name using getter method
print(per.getage())   # Access private age using getter method


#. Create a Person class with private __age. Add a setter that changes the age.
class person :
    def __init__(self,age):
       self.__age = age 

    def getage(self):
        return self.__age  # Getter method to access private age

    def setage(self,age): #setter method to change the private age
        self.__age = age 


per=person(34) # Create object and pass age

print(per.getage())  # Access private age using getter method

per.setage(45)  # Change the private age using setter method

print(per.getage())  # Access updated private age using getter method

# QUESTION 4
#
# Create a Student class with private __marks.
# Create:
# 1. A getter getmarks() to read the marks.
# 2. A setter setmarks() to change the marks.
#
# Change the marks from 80 to 90 using the setter.
#
# Example:
# Initial marks → 80
# setmarks(90) → marks changed to 90
class Student :
    def __init__(self,marks):
        self.__marks = marks # Private attribute to store marks

    def getmarks(self):
        return self.__marks # Getter method to access private marks

    def setmarks(self,marks): # Setter method to change private marks
        self.__marks =marks 

mar=Student(80) # Create object and pass initial marks
print(mar.getmarks()) # Access private marks using getter method
mar.setmarks(90) # Change the private marks using setter method
print(mar.getmarks()) # Access updated private marks using getter method

# Create a BankAccount class with private __balance.
# Create a deposit(amount) method that adds money to the balance.
#
# Example:
# deposit(500) → balance increases by 500
class BankAccount:
    def __init__(self,balance):
        self.__balance = balance # Private attribute to store balance

    def deposit(self,amount): # Method to add money to the balance
        self.__balance += amount # Add amount to the private balance += means balance amount = balance amount + amount

    def getbalance(self):
        return self.__balance # Getter method to access private balance

amount = BankAccount(1000) # Create object and pass initial balance
print(amount.getbalance()) # Access private balance using getter method
amount.deposit(500) # Deposit money to the balance
print(amount.getbalance()) # Access updated private balance using getter method



# QUESTION 6
#
# Create a BankAccount class with private __balance.
#
# Create:
# 1. deposit(amount)
# 2. withdraw(amount)
# 3. getbalance()
#
# Withdrawal should happen only if the amount is less than or equal to the balance.
#
# Hint:
# In withdraw(), check whether the withdrawal amount is <= balance.
class BankAccount :
    def __init__(self,balance):
        self.__balance = balance # Private attribute to store balance


    def deposit(self,amount): # Method to add money to the balance
        self.__balance += amount # Add amount to the private balance

    def withdraw(self,amount): # Method to withdraw money from the balance
        if amount <= self.__balance: # Check if withdrawal amount is less than or equal to balance
            self.__balance -= amount # Subtract amount from the private balance
        else :
            print("insufficient balance") # Print message if withdrawal amount is greater than balance

    def getbalance(self):
        return self.__balance # Getter method to access private balance

ac=BankAccount(1000) # Create object and pass initial balance
print(ac.getbalance()) # Access private balance using getter method
ac.withdraw(900) # Withdraw money from the balance
print(ac.getbalance()) # Access updated private balance using getter method
ac.withdraw(600) # Attempt to withdraw more than the balance
print(ac.getbalance()) # Access private balance using getter method its say insufficient balance because we are trying to withdraw more than the balance



# QUESTION 7
#
# Create a Student class with private __marks.
# Create a setter that only accepts marks between 0 and 100.
#
# Example:
# setmarks(85) → accepted
# setmarks(150) → rejected
#
# Hint:
# Use a condition to check whether marks are between 0 and 100.

class Student :
    def __init__(self,marks):
        self.__marks = marks # Private attribute to store marks

    def getmarks(self):
        return self.__marks # Getter method to access private marks

    def setmarks(self,marks): # Setter method to change private marks
        if 0<= marks <=100 : #check if marks are beetween 0 and 100 
            self.__marks = marks #if marks are beetween 0 and 100 then change the private marks
        else :print("marks are rejected") #if marks are not beetween 0 and 100 then print rejected



st= Student(85) # Create object and pass initial marks
print(st.getmarks()) # Access private marks using getter method
st.setmarks(150) # Attempt to set marks to 150 (rejected)
print(st.getmarks()) # Access private marks using getter method
st.setmarks(90) # Set marks to 90 (accepted)
print(st.getmarks()) # Access private marks using getter method


#QUESTION8
# Create a Person class with private __name and __age.
# Create getters and setters for both attributes.
# The age setter should only accept non-negative ages.
#
# Example:
# setage(25) → accepted
# setage(-5) → rejected


class person :
    def __init__(self,name,age):
        self.__name = name 
        self.__age = age 

    def getname(self):
        return self.__name # Getter method to access private name
    def getage(self):
        return self.__age # Getter method to access private age 

    def setname(self,name):
        self.__name = name # Setter method to change private name
    def setage(self,age): # Setter method to change private age
        self.__age= age  
        if age>0 : #check if age is negative
            print("age is accepted ") #if age is nagative then print accepted
        else : print("age is rejected") #if age is not nagative then print rejected

per=person("tabish",23) # Create object and pass initial name and age
print(per.getname()) # Access private name using getter method
print(per.getage()) # Access private age using getter method
per.setage(90) # Attempt to set age to 90 (accepted)
print(per.getage()) # Access updated private age using getter method
per.setage(-5) # Attempt to set age to -5 (rejected)

