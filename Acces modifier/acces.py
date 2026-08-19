# THERE ARE THREE TYPES OF MODIFIERS IN PYTHON:
# 1.PUBLIC ACCESS MODIFIER : PUBLIC MEMBERS ARE ACCESSIBLE FROM ANYWHERE IN THE PROGRAM like class, object, derived class, and even outside the class. By default, all members of a class are public in Python.

class Person:
    def __init__(self,name,age):
        self.name= name 
        self.age= age 

per = Person("tanbis",24)
print(per.name) # this is called public access modifier because we can access this attribute from outside the class



#2.PROTECTED ACCESS MODIFIER : PROTECTED MEMBERS ARE ACCESSIBLE FROM WITHIN THE CLASS AND ITS SUBCLASSES. In Python, we use a single underscore (_) before the member name to indicate that it is protected.    

class Person :
    def __init__(self,name,age):
        self._name=name 
        self._age= age 
per=Person("tabish",23)
print(per._name) # this is called protected access modifier because we can access this attribute from outside the class but it is not recommended to do so. It is a convention to indicate that the member is intended for internal use only.   


#3.PRIVATE ACCESS MODIFIER : PRIVATE MEMBERS ARE ACCESSIBLE ONLY WITHIN THE CLASS. In Python, we use a double underscore (__) before the member name to indicate that it is private.
class Person:
    def __init__(self,name,age):
        self.__name=name 
        self.__age=age

per=Person("tabishh",22)
print(per._Person__name) # __name is a private attribute.
# Python uses name mangling:
# __name → _Person__name
# Direct access using per.__name is not allowed normally in private access modifier. We can access it using the name mangling technique as shown above.
# this is called private access modifier because we can access this attribute only from within the class.



#NOTE :  WE CAN ACCES ALL THREE TYPES OF MODIFIERS INSIDE THE CLASS BUT OUTSIDE THE CLASS WE CAN ACCES ONLY PUBLIC AND PROTECTED MEMBERS. PRIVATE MEMBERS ARE NOT ACCESSIBLE OUTSIDE THE CLASS.
class Person:
    name = "Tabish"       # Public
    _age = 23             # Protected
    __salary = 50000      # Private

    def show(self):
        print(self.name)       # ✅ Public
        print(self._age)       # ✅ Protected
        print(self.__salary)   # ✅ Private


per = Person()
per.show()