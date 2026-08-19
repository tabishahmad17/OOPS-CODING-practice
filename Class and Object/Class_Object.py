class person:
    name = "tabish"
    age = 25

per = person()       # ← OBJECT IS CREATED HERE

print(per.name)      # tabish
print(per.age)      # 25
print(type(per))     # <class '__main__.person'>
print(type(person))  # <class 'type'>

#second example

class mobile :
    name =" sumsung"
    price = 20000

mob = mobile()       # ← OBJECT IS CREATED HERE wehen we () is used after class name then it is called object creation
print(mob.name)      # sumsung  
print(mob.price)     # 20000
mob.colour = "black"  # ← ATTRIBUTE IS ADDED HERE when we create an object we can add new attribute to that object
print(mob.colour)    # black


