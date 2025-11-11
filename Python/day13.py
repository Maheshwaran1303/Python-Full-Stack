# class ClassName:
#     # Constructor - called when an object is created
#     def __init__(self, parameter1, parameter2):
#         self.parameter1 = parameter1  # attribute
#         self.parameter2 = parameter2

#     # Method (function inside a class)
#     def method_name(self):
#         print("This is a method.")

# # Creating an object (instance)
# obj1 = ClassName(value1, value2)
# obj2 = ClassName(value3, value4)

# class Car:
#     def __init__(self, brand, model, year):
#         self.brand = brand
#         self.model = model
#         self.year = year

#     def start_engine(self):
#         print(f"The {self.brand} {self.model}'s engine is now running.")

# car1 = Car("Tesla", "Model 3", 2024)
# car2 = Car("Toyota", "Corolla", 2022)

# print(car1.brand)
# print(car2.brand)
# print(car2.year)

# car1.start_engine()
# car2.start_engine()


# Parent class
# class Vehicle:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model

#     def start(self):
#         print(f"{self.brand} {self.model} is starting...")

# # Child class inherits from Vehicle
# class Car(Vehicle):
#     def __init__(self, brand, model, doors):
#         # Call parent constructor
#         super().__init__(brand, model)
#         self.doors = doors

#     def open_trunk(self):
#         print(f"{self.brand} {self.model}'s trunk is open.")

# # Another child class
# class Bike(Vehicle):
#     def kick_start(self):
#         print(f"{self.brand} {self.model} is kick-started.")

# # Create objects
# car1 = Car("Tesla", "Model 3", 4)
# bike1 = Bike("Yamaha", "R15")

# car1.start()       # Inherited from Vehicle
# car1.open_trunk()  # Child method

# bike1.start()      # Inherited from Vehicle
# bike1.kick_start() # Child method



# class BankAccount:
#     def __init__(self, balance):
#         self.__balance = balance   # private attribute

#     # Getter method - to access private data
#     def get_balance(self):
#         return self.__balance

#     # Setter method - to modify private data safely
#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount
#         else:
#             print("Deposit amount must be positive!")

#     def withdraw(self, amount):
#         if 0 < amount <= self.__balance:
#             self.__balance -= amount
#         else:
#             print("Invalid withdrawal amount!")

# # Using the class
# account = BankAccount(1000)

# # print(account.__balance)

# # Access through methods only
# account.deposit(500)
# print(account.get_balance())  # 1500

# account.withdraw(300)
# print(account.get_balance())  # 1200

# # Trying to access private variable directly
# print(account.__balance)  # ❌ Error: AttributeError

from abc import ABC, abstractmethod

class Car(ABC):
    def __init__(self, name):
        self.name = name
    @abstractmethod
    def accelarate(self):
        print(f"{self.name} is moving.")
    def brake(self):
        print(f"{self.name} is stopped.")

class Musk(Car):
    def accelarate(self):
        print("Musk car is moving")
        
class Tata(Car):
    def brake(self):
        print("Tata car is stopped")


car1 = Musk("Tesla")
car2 = Tata("Toyota")

car1.accelarate()
car1.brake()
        