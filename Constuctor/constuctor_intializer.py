class Person:

    # __init__() = constructor / initializer
    # It automatically runs whenever we create a new object
    def __init__(self, name, age):

        # self = reference to the current object
        # self.name = store name inside the current object
        # name = value received from the user
        self.name = name

        # Store age inside the current object
        self.age = age

# Creating objects
# "tabish" and 23 are passed to __init__()
per1 = Person("tabish", 23)

# "sachin" and 29 are passed to __init__()
per2 = Person("sachin", 29)

# Accessing object data
print(per1.name)    # tabish
print(per2.name)    # sachin

#note in python we can not creates multiple init methods in a class if we create multiple init methods then the last init method will be considered and all other init methods will be ignored.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __init__(self,name):
        self.name = name
per1 = Person("tabish", 23)  # ← ERROR: becouse in this case the last init method will be considered and it only takes one argument but we are passing two arguments so it will give error

#DEFAULT ARGUMENTS IN INIT METHOD
class person :
    def __init__(self,name,age=0,city="varanasi"): # in here its called default arguments because if we do not pass any value for age and city then it will take default values of age and city
        self.name=name
        self.age=age
        self.city=city
per1=person("tabish")
per2=person("sachin",29)    
per3=person("rohit")  # ← here we are not passing age and city so it will take default values of age and city
print(per1.name,per1.age,per1.city)  # tabish 0 varanasi
print(per2.name,per2.age,per2.city)  # sachin 29 varanasi
print(per3.name,per3.age,per3.city)  # rohit 0 varanasi

#initializer and instance variables
class person :
    country="india"  # ← this is class variable because it is defined outside the init method and it is shared by all objects of the class
    def __init__(self,name,age):
        self.name=name  # ← this is instance variable because it is defined inside the init method and it is unique for each object of the class
        self.age=age

per1=person("tabish",23)
per2=person("sachin",29)


print(per1.name,per1.country) #tabish india
print(per2.name,per2.country) #sachin india

#SO THE DIFFRENCE BETWEEN CLASS INITIALIZER AND INSTANCE VARIABLE IS THAT INITIALIZE VARIABLE LIKE COUNTRY IS NOT CHANGE OR YOU CAN SAY IT IS SHARED BY ALL OBJECTS OF THE CLASS BUT INSTANCE VARIABLE LIKE NAME AND AGE IS UNIQUE FOR EACH OBJECT OF THE CLASS THIS IS THE BASIC DIFFRENCE BETWEEN CLASS LEVEL PROPERTY AND INSTANCE OR OBJECT LEVEL PROPERTY.