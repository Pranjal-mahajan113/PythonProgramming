class vehicle:
    def start(self):
        print("Vehicle startted")

class car(vehicle):
    pass

car1=car()
car1.start()


#1
class Animal:
    def eat(self):
        print("eating")
class Dog(Animal):
    pass

dog=Dog()
dog.eat()

#2
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class Employee(Person):
    def __init__(self, name, age, salary):
        super().__init__(name, age)
        self.salary = salary


emp1 = Employee("Neha", 23, 30000)

print(emp1.name)
print(emp1.age)
print(emp1.salary)