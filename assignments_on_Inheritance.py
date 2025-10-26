#Assignments on Inheritance
#1 Create a Motorcycle class that inherits from Vehicle and adds a has_sidecar attribute.
# Parent class
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display_info(self):
        print(f"Brand: {self.brand}, Model: {self.model}")

# Child class
class Motorcycle(Vehicle):
    def __init__(self, brand, model, has_sidecar):
        super().__init__(brand, model)   # Call parent constructor
        self.has_sidecar = has_sidecar   # New attribute for Motorcycle

    def display_info(self):
        super().display_info()   # Reuse parent method
        print(f"Has sidecar: {self.has_sidecar}")

# Test
bike1 = Motorcycle("Honda", "CBR500R", False)
bike2 = Motorcycle("Ural", "Gear Up", True)

bike1.display_info()
bike2.display_info()
###I have a car Rivo, and here another car, which is at the side of my car isCultus
##Done
        
    
# 2Create a Developer class that inherits from both Person and Employee and adds a programming_language attribute.
# Parent class 1
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


# Parent class 2
class Employee:
    def __init__(self, salary, position):
        self.salary = salary
        self.position = position


# Child class inheriting from both Person and Employee
class Developer(Person, Employee):
    def __init__(self, name, age, salary, position, programming_language):
        # Initialize parent classes
        Person.__init__(self, name, age)
        Employee.__init__(self, salary, position)
        
        # Developer-specific attribute
        self.programming_language = programming_language

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Position: {self.position}")
        print(f"Salary: {self.salary}")
        print(f"Programming Language: {self.programming_language}")


# Create Developer objects
dev1 = Developer("Ali", 25, 80000, "Software Engineer", "Python")
dev2 = Developer("Ayesha", 28, 95000, "Full Stack Developer", "JavaScript")

# Display developer details
dev1.display_info()
print()
dev2.display_info()
####Done

# 3Create a Bird class inheriting from Animal and override eat(). Add a fly() method.
# Parent class
class Animal:
    def eat(self):
        print("The animal is eating.")

# Child class
class Bird(Animal):
    def eat(self):  
        print("The bird is pecking at its food.")

    def fly(self):  
        print("The bird is flying in the sky.")

# Test
sparrow = Bird()
sparrow.eat()   
sparrow.fly()   
###|Done


# 4.Implement multiple inheritance: Create Amphibian inheriting from Swimmer and Walker (define Walker with a walk() method).
# Parent class 1
class Swimmer:
    def swim(self):
        print("I can swim in water.")

# Parent class 2
class Walker:
    def walk(self):
        print("I can walk on land.")

# Child class with multiple inheritance
class Amphibian(Swimmer, Walker):
    def live(self):
        print("I can live both on land and in water.")

# Test
frog = Amphibian()
frog.swim()  
frog.walk()   
frog.live()   
###Done

# 5.Use super() in a subclass to extend a method.
# Parent class
class Person:
    def __init__(self, name):
        self.name = name

    def display_info(self):
        print(f"Name: {self.name}")

# Child class extending the method using super()
class Employee(Person):
    def __init__(self, name, salary):
        super().__init__(name)   # Call the parent class constructor
        self.salary = salary

    def display_info(self):
        super().display_info()   # Call the parent version first
        print(f"Salary: {self.salary}")

# Test
emp = Employee("Amna", 50000)
emp.display_info()
###Done

# 6Write a polymorphic function that takes a list of shapes (e.g., Circle, Rectangle inheriting from Shape) and calls area() on each.

import math

# Base class
class Shape:
    def area(self):
        raise NotImplementedError("Subclass must implement area method")

# Derived class 1
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

# Derived class 2
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

# Polymorphic function
def calculate_areas(shapes):
    for shape in shapes:
        print(f"{shape.__class__.__name__} area: {shape.area()}")

# Testing polymorphism
shapes_list = [
    Circle(5),
    Rectangle(4, 6),
    Circle(2.5)
]

calculate_areas(shapes_list)
###DOne