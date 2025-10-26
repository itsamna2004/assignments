#assignment on method and constructor

# 1.create a class employee with name and salary. add a instance method to display details.
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
   
   
    def display_info(self):
            print(f"Name: {self.name}, Salary:{self.salary}")
        
s1 = Employee("abc", 12435)
s1.display_info()    #Name: abc, Salary:12435

# 2. Add a class method to keep track of total employee created.
class Employee:
    
    total_employees = 0  

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.total_employees += 1  # Increment counter when new employee is created

    def display_info(self):
        print(f"Name: {self.name}, Salary: {self.salary}")

    @classmethod
    def get_total_employees(cls):
        print(f"Total Employees: {cls.total_employees}")

e1 = Employee("Ali", 50000)
e2 = Employee("Sara", 60000)

e1.display_info()
e2.display_info()

Employee.get_total_employees()  #Name: Ali, Salary: 50000
# #Name: Sara, Salary: 60000    
# #Total Employees: 2


# # 3. create a math class with a static method to check if a number is prime.
class Math:
    @staticmethod
    def is_prime(number):
        if number <= 1:
            return False
        for i in range(2, int(number ** 0.5) + 1):
            if number % i == 0:
                return False
        return True

print(Math.is_prime(7))   # True
print(Math.is_prime(10))  # False
print(Math.is_prime(1))   # False


# 4. make a class account with a private attribute_balance . use @property and @setter to manange balance safely
class Account:
    def __init__(self, initial_balance=0):
        self._balance = initial_balance  # Private attribute

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, amount):
        if amount < 0:
            print(" Balance cannot be negative!")
        else:
            self._balance = amount
            print(f" Balance updated to: {self._balance}")

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            print(f"Deposited: {amount}. New balance: {self._balance}")
        else:
            print(" Deposit amount must be positive!")

    def withdraw(self, amount):
        if 0 < amount <= self._balance:
            self._balance -= amount
            print(f"Withdrew: {amount}. Remaining balance: {self._balance}")
        else:
            print(" Insufficient funds or invalid amount!")

acc = Account(1000)
print("Current Balance:", acc.balance)   # Using getter

acc.deposit(500)
acc.withdraw(200)

acc.balance = -50     # Invalid update (handled safely)
acc.balance = 3000    # Valid update

print("Final Balance:", acc.balance)
# Current Balance: 1000
# Deposited: 500. New balance: 1500
# Withdrew: 200. Remaining balance: 1300
#  Balance cannot be negative!
#  Balance updated to: 3000
# Final Balance: 3000
# #Done

# 5.write  a block class with _init_ and test creating multiiple objects with different attributes.
class Block:
    def __init__(self, color, size, material):
        self.color = color
        self.size = size
        self.material = material

    def display_info(self):
        print(f"Block Color: {self.color}, Size: {self.size}, Material: {self.material}")

block1 = Block("Red", "Small", "Wood")
block2 = Block("Blue", "Medium", "Plastic")
block3 = Block("Green", "Large", "Metal")

block1.display_info()
block2.display_info()
block3.display_info()
#Done
#Block Color: Red, Size: Small, Material: Wood
#Block Color: Blue, Size: Medium, Material: Plastic
#Block Color: Green, Size: Large, Material: Metal
