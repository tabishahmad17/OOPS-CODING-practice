#Single inheritance is when one child class inherits from one parent class.
class Animal:
    def eat(self):
        print("Eating")


class Dog(Animal):
    pass


dog = Dog()
dog.eat()


#Multilevel Inheritance
#Multilevel inheritance is when a class inherits from another child class, creating a chain of inheritance.
class Animal:
    def eat(self):
        print("Eating")


class Dog(Animal):
    def bark(self):
        print("Barking")


class Puppy(Dog):
    def play(self):
        print("Playing")


p = Puppy()

p.eat()
p.bark()
p.play()

#Multiple Inheritance
#Multiple inheritance is when one child class inherits from two or more parent classes
class Father:
    def work(self):
        print("Father is working")


class Mother:
    def cook(self):
        print("Mother is cooking")


class Child(Father, Mother):
    pass


c = Child()

c.work()
c.cook()

#Hierarchical Inheritance
#Hierarchical inheritance is when multiple child classes inherit from the same parent class.
class Animal:
    def eat(self):
        print("Eating")


class Dog(Animal):
    def bark(self):
        print("Barking")


class Cat(Animal):
    def meow(self):
        print("Meowing")


dog = Dog()
cat = Cat()

dog.eat()
cat.eat()

#Hybrid Inheritance
#Hybrid inheritance is a combination of two or more types of inheritance.
class Animal:
    def eat(self):
        print("Eating")


class Dog(Animal):
    def bark(self):
        print("Barking")


class Cat(Animal):
    def meow(self):
        print("Meowing")


class Puppy(Dog, Cat):
    pass


p = Puppy()

p.eat()
p.bark()
p.meow()