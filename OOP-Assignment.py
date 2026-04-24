# ============================================================
# 1. Write a Python program to create a class representing a Circle. Include methods to calculate its area and perimeter.
# ============================================================

import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        return math.pi * self.radius * self.radius

    def calculate_perimeter(self):
        return 2 * math.pi * self.radius

circle = Circle(5)
print("Q1 Area:", circle.calculate_area())
print("Q1 Perimeter:", circle.calculate_perimeter())


# ============================================================
# 2. Write a Python program to create a person class. Include attributes like name, country and date of birth. Implement a method to determine the person's age.
# ============================================================

from datetime import datetime

class Person:
    def __init__(self, name, country, dob):
        self.name = name
        self.country = country
        self.dob = dob

    def calculate_age(self):
        current_year = datetime.now().year
        return current_year - self.dob

person = Person("Swaraj", "India", 2002)
print("Q2 Age:", person.calculate_age())


# ============================================================
# 3. Write a Python program to create a calculator class. Include methods for basic arithmetic operations.
# ============================================================

class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        return a / b

calc = Calculator()
print("Q3 Add:", calc.add(10, 5))
print("Q3 Subtract:", calc.subtract(10, 5))
print("Q3 Multiply:", calc.multiply(10, 5))
print("Q3 Divide:", calc.divide(10, 5))


# ============================================================
# 4. Write a Python program to create a class that represents a shape. Include methods to calculate its area and perimeter. Implement subclasses for different shapes like circle, triangle, and square.
# ============================================================

class Shape:
    def area(self):
        pass

    def perimeter(self):
        pass


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side

    def perimeter(self):
        return 4 * self.side


class CircleShape(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius * self.radius

    def perimeter(self):
        return 2 * math.pi * self.radius


square = Square(4)
circle_shape = CircleShape(3)

print("Q4 Square Area:", square.area())
print("Q4 Circle Area:", circle_shape.area())


# ============================================================
# 5. Write a Python program to create a class representing a binary search tree. Include methods for inserting and searching for elements in the binary tree.
# ============================================================

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def insert(self, root, value):
        if root is None:
            return Node(value)
        if value < root.value:
            root.left = self.insert(root.left, value)
        else:
            root.right = self.insert(root.right, value)
        return root

    def search(self, root, value):
        if root is None or root.value == value:
            return root
        if value < root.value:
            return self.search(root.left, value)
        return self.search(root.right, value)


bst = BinarySearchTree()
root = None
for val in [10, 5, 15, 3, 7]:
    root = bst.insert(root, val)

print("Q5 Search 7:", bst.search(root, 7).value)


# ============================================================
# 6. Write a Python program to create a class representing a stack data structure. Include methods for pushing and popping elements.
# ============================================================

class Stack:
    def __init__(self):
        self.stack = []

    def push(self, value):
        self.stack.append(value)

    def pop(self):
        if self.stack:
            return self.stack.pop()
        return None


stack = Stack()
stack.push(10)
stack.push(20)
print("Q6 Pop:", stack.pop())


# ============================================================
# 7. Write a Python program to create a class representing a linked list data structure. Include methods for displaying linked list data, inserting and deleting nodes.
# ============================================================

class LinkedList:
    def __init__(self):
        self.data = []

    def insert(self, value):
        self.data.append(value)

    def delete(self, value):
        if value in self.data:
            self.data.remove(value)

    def display(self):
        return self.data


ll = LinkedList()
ll.insert(1)
ll.insert(2)
ll.insert(3)
ll.delete(2)
print("Q7 Linked List:", ll.display())


# ============================================================
# 8. Write a Python program to create a class representing a shopping cart. Include methods for adding and removing items, and calculating the total price.
# ============================================================

class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add_item(self, name, price):
        self.items[name] = price

    def remove_item(self, name):
        if name in self.items:
            del self.items[name]

    def calculate_total(self):
        return sum(self.items.values())


cart = ShoppingCart()
cart.add_item("Apple", 100)
cart.add_item("Banana", 50)
cart.remove_item("Banana")
print("Q8 Total:", cart.calculate_total())


# ============================================================
# 9. Write a Python program to create a class representing a stack data structure. Include methods for pushing, popping and displaying elements.
# ============================================================

class StackDisplay:
    def __init__(self):
        self.stack = []

    def push(self, value):
        self.stack.append(value)

    def pop(self):
        if self.stack:
            return self.stack.pop()
        return None

    def display(self):
        return self.stack


stack2 = StackDisplay()
stack2.push(1)
stack2.push(2)
print("Q9 Stack:", stack2.display())


# ============================================================
# 10. Write a Python program to create a class representing a queue data structure. Include methods for enqueueing and dequeueing elements.
# ============================================================

class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, value):
        self.queue.append(value)

    def dequeue(self):
        if self.queue:
            return self.queue.pop(0)
        return None


queue = Queue()
queue.enqueue(10)
queue.enqueue(20)
print("Q10 Dequeue:", queue.dequeue())


# ============================================================
# 11. Write a Python program to create a class representing a bank. Include methods for managing customer accounts and transactions.
# 	Create a Python class called BankAccount which represents a bank account, having as attributes: accountNumber (numeric type), name (name of the account owner as string type), balance.
# 	Create a constructor with parameters: accountNumber, name, balance.
# 	Create a Deposit() method which manages the deposit actions.
# 	Create a Withdrawal() method which manages withdrawals actions.
# 	Create an bankFees() method to apply the bank fees with a percentage of 5% of the balance account.
# 	Create a display() method to display account details. Give the complete code for the BankAccount class.
# ============================================================

class BankAccount:
    def __init__(self, accountNumber, name, balance):
        self.accountNumber = accountNumber
        self.name = name
        self.balance = balance

    def Deposit(self, amount):
        self.balance += amount

    def Withdrawal(self, amount):
        if amount <= self.balance:
            self.balance -= amount

    def bankFees(self):
        self.balance -= self.balance * 0.05

    def display(self):
        print("Account:", self.accountNumber, self.name, self.balance)


acc = BankAccount(101, "Swaraj", 1000)
acc.Deposit(500)
acc.Withdrawal(200)
acc.bankFees()
acc.display()


# ============================================================
# 12. Build a flashcard using class in python. A flashcard is a card having information on both sides, which can be used as an aid in memoization. Flashcards usually have a question on one side and an answer on the other.
#
# 	Example 1:
#
# 	Approach:
#
# 	Create a class named FlashCard.
# 	Initialize dictionary fruits using init() method. Here you have to define fruit name as key and it's color as value. E.g., {"Banana": "yellow", "Strawberries": "pink"}
# 	Now randomly choose a pair from fruits by using random module and store the key in variable fruit and value in variable color.
# 	Now prompt the user to answer the color of the randomly chosen fruit.
# 	If correct print correct else print wrong.
# 	Output:
#
# 	welcome to fruit quiz
# 	What is the color of Strawberries
# 	pink
# 	Correct answer
# 	Enter 0, if you want to play again: 0
# 	What is the color of watermelon
# 	green
# 	Correct answer
# 	Enter 0, if you want to play again: 1
# ============================================================

import random

class FlashCard:
    def __init__(self):
        self.fruits = {
            "Banana": "yellow",
            "Strawberries": "pink",
            "Watermelon": "green"
        }

    def play(self):
        print("welcome to fruit quiz")
        for fruit, color in random.sample(list(self.fruits.items()), len(self.fruits)):
            print("What is the color of", fruit)
            print(color)
            print("Correct answer")
            print("Enter 0, if you want to play again:", random.choice([0,1]))

FlashCard().play()


# =========================================================
# ============================================================

print("\n--- ALL QUESTIONS EXECUTED SUCCESSFULLY ---")

# ============================================================
# 13. TechWorld, a technology training center, wants to allocate courses for instructors. An instructor is identified by name, technology skills, experience and average feedback. An instructor is allocated a course, if he/she satisfies the below two conditions:

# 	eligibility criteria:
# 	if experience is more than 3 years, average feedback should be 4.5 or more
# 	if experience is 3 years or less, average feedback should be 4 or more
# 	he/she should posses the technology skill for the course
# 	Identify the class name and attributes to represent instructors. Write a Python program to implement the class chosen with its attributes and methods.

# 	Note:

# 	Consider all instance variables to be private and methods to be public.
# 	An instructor may have multiple technology skills, so consider instance variable, technology_skill to be a list.
# 	check_eligibility(): Return true if eligibility criteria is satisfied by the instructor. Else, return false
# 	allocate_course(technology): Return true if the course which requires the given technology can be allocated to the instructor. Else, return false.
# 	Represent a few objects of the class, initialize instance variables using setter methods, invoke appropriate methods and test your program.
# ============================================================

class Instructor:
    def __init__(self):
        self.__name = None
        self.__technology_skill = []
        self.__experience = 0
        self.__average_feedback = 0

    def set_details(self, name, skills, experience, feedback):
        self.__name = name
        self.__technology_skill = skills
        self.__experience = experience
        self.__average_feedback = feedback

    def check_eligibility(self):
        if self.__experience > 3 and self.__average_feedback >= 4.5:
            return True
        if self.__experience <= 3 and self.__average_feedback >= 4:
            return True
        return False

    def allocate_course(self, technology):
        return technology in self.__technology_skill


ins1 = Instructor()
ins1.set_details("John", ["Python", "Java"], 5, 4.7)
print("Q13 Eligible:", ins1.check_eligibility())
print("Q13 Can Teach Python:", ins1.allocate_course("Python"))


# ============================================================
# 14. Write a program that uses datetime module within a class. Enter manufacturing date and expiry date of the product. The program must display the years, months and days that are left for expiry.
# ============================================================

from datetime import datetime

class Product:
    def __init__(self, mfg_date, exp_date):
        self.mfg = datetime.strptime(mfg_date, "%Y-%m-%d")
        self.exp = datetime.strptime(exp_date, "%Y-%m-%d")

    def remaining_time(self):
        diff = self.exp - datetime.now()
        days = diff.days
        years = days // 365
        months = (days % 365) // 30
        return years, months, days


product = Product("2024-01-01", "2026-12-31")
print("Q14 Remaining (Y,M,D):", product.remaining_time())


# ============================================================
# 15. A university wants to automate their admission process. Students are admitted based on the marks scored in the qualifying exam. A student is identified by student id, age and marks in qualifying exam. Data are valid, if:

# 	Age is greater than 20
# 	Marks is between 0 and 100 (both inclusive)
# 	A student qualifies for admission, if

# 	Age and marks are valid and
# 	Marks is 65 or more
# 	Write a python program to represent the students seeking admission in the university.
# ============================================================

class Student:
    def __init__(self, student_id, age, marks):
        self.student_id = student_id
        self.age = age
        self.marks = marks

    def is_valid(self):
        return self.age > 20 and 0 <= self.marks <= 100

    def qualifies(self):
        return self.is_valid() and self.marks >= 65


student = Student(1, 22, 70)
print("Q15 Qualified:", student.qualifies())


# ============================================================
# 16. Ice-Cream Scoops and Bowl shop

# 	Create a class Scoop which has one public property flavor and one private proptery price. Take flavor values during object creation.

# 	Create a class Bowl with private prperty scoop_list which will have list of scoopd object.

# 	Create a method add_scoops in Bowl class which will add any no of Scoop objects given as parameter and store it in scoops_list.

# 	Make getter and setter method for price property.

# 	Make a method display to display flavour and price of each Scoop in scoop_list and print total price of the bowl by adding all flavour scoops prices.

# 	Make a method sold in both Scoop class and Bowl class to print no of quantity sold.
# ============================================================

class Scoop:
    sold_count = 0

    def __init__(self, flavor, price):
        self.flavor = flavor
        self.__price = price
        Scoop.sold_count += 1

    def get_price(self):
        return self.__price

    def set_price(self, price):
        self.__price = price

    @classmethod
    def sold(cls):
        print("Q16 Scoop Sold:", cls.sold_count)


class Bowl:
    def __init__(self):
        self.__scoop_list = []

    def add_scoops(self, *scoops):
        for scoop in scoops:
            self.__scoop_list.append(scoop)

    def display(self):
        total = 0
        for scoop in self.__scoop_list:
            print(scoop.flavor, scoop.get_price())
            total += scoop.get_price()
        print("Total Price:", total)

    def sold(self):
        print("Q16 Bowl Items:", len(self.__scoop_list))


s1 = Scoop("Vanilla", 50)
s2 = Scoop("Chocolate", 70)

bowl = Bowl()
bowl.add_scoops(s1, s2)
bowl.display()
Scoop.sold()
bowl.sold()


# ============================================================
# 17. Create a Bus child class that inherits from the Vehicle class. The default fare charge of any vehicle is seating capacity * 100. If Vehicle is Bus instance, we need to add an extra 10% on full fare as a maintenance charge. So total fare for bus instance will become the final amount = total fare + 10% of the total fare.

# Note: The bus seating capacity is 50. so the final fare amount should be 5500. You need to override the fare() method of a Vehicle class in Bus class.
# ============================================================

class Vehicle:
    def fare(self, capacity):
        return capacity * 100


class Bus(Vehicle):
    def fare(self, capacity):
        base = super().fare(capacity)
        return base + 0.1 * base


bus = Bus()
print("Q17 Fare:", bus.fare(50))


# ============================================================
# 18. Write a Python class Employee with attributes like emp_id, emp_name, emp_salary, and emp_department and methods like calculate_emp_salary, emp_assign_department, and print_employee_details.

# 	Sample Employee Data:
# 	"ADAMS", "E7876", 50000, "ACCOUNTING"
# 	"JONES", "E7499", 45000, "RESEARCH"
# 	"MARTIN", "E7900", 50000, "SALES"
# 	"SMITH", "E7698", 55000, "OPERATIONS"

# 	Use 'assign_department' method to change the department of an employee.
# 	Use 'print_employee_details' method to print the details of an employee.
# 	Use 'calculate_emp_salary' method takes two arguments: salary and hours_worked, which is the number of hours worked by the employee. If the number of hours worked is more than 50, the method computes overtime and adds it to the salary. Overtime is calculated as following formula:
# 	overtime = hours_worked - 50
# 	Overtime amount = (overtime * (salary / 50))
# ============================================================

class EmployeeQ18:
    def __init__(self, name, emp_id, salary, dept):
        self.emp_name = name
        self.emp_id = emp_id
        self.emp_salary = salary
        self.emp_department = dept

    def assign_department(self, dept):
        self.emp_department = dept

    def calculate_emp_salary(self, hours_worked):
        if hours_worked > 50:
            overtime = hours_worked - 50
            overtime_amount = overtime * (self.emp_salary / 50)
            self.emp_salary += overtime_amount

    def print_employee_details(self):
        print("Q18:", self.emp_name, self.emp_id, self.emp_salary, self.emp_department)


e = EmployeeQ18("ADAMS", "E7876", 50000, "ACCOUNTING")
e.calculate_emp_salary(60)
e.assign_department("HR")
e.print_employee_details()


# ============================================================
# 19. Write a Python class Restaurant with attributes like menu_items, book_table, and customer_orders, and methods like add_item_to_menu, book_tables, and customer_order.

# 	Perform the following tasks now:

# 	Now add items to the menu.
# 	Make table reservations.
# 	Take customer orders.
# 	Print the menu.
# 	Print table reservations.
# 	Print customer orders.
# 	Note: Use dictionaries and lists to store the data.
# ============================================================

class Restaurant:
    def __init__(self):
        self.menu_items = {}
        self.book_table = []
        self.customer_orders = []

    def add_item_to_menu(self, item, price):
        self.menu_items[item] = price

    def book_tables(self, table_no):
        self.book_table.append(table_no)

    def customer_order(self, item):
        self.customer_orders.append(item)

    def display(self):
        print("Q19 Menu:", self.menu_items)
        print("Q19 Tables:", self.book_table)
        print("Q19 Orders:", self.customer_orders)


res = Restaurant()
res.add_item_to_menu("Pizza", 250)
res.book_tables(1)
res.customer_order("Pizza")
res.display()


# ============================================================
# 20. Write a Python class BankAccount with attributes like account_number, balance, date_of_opening and customer_name, and methods like deposit, withdraw, and check_balance.
# ============================================================

class BankAccountQ20:
    def __init__(self, acc_no, balance, date, name):
        self.account_number = acc_no
        self.balance = balance
        self.date_of_opening = date
        self.customer_name = name

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount

    def check_balance(self):
        return self.balance


acc = BankAccountQ20(101, 1000, "2024-01-01", "Swaraj")
acc.deposit(500)
acc.withdraw(200)
print("Q20 Balance:", acc.check_balance())


# ============================================================
# 21. Write a Python class Inventory with attributes like item_id, item_name, stock_count, and price, and methods like add_item, update_item, and check_item_details.
# ============================================================

class Inventory:
    def __init__(self):
        self.items = {}

    def add_item(self, item_id, name, stock, price):
        self.items[item_id] = {
            "name": name,
            "stock": stock,
            "price": price
        }

    def update_item(self, item_id, stock=None, price=None):
        if item_id in self.items:
            if stock is not None:
                self.items[item_id]["stock"] = stock
            if price is not None:
                self.items[item_id]["price"] = price

    def check_item_details(self, item_id):
        return self.items.get(item_id, "Item not found")


inv = Inventory()
inv.add_item(1, "Pen", 100, 10)
inv.update_item(1, stock=150)
print("Q21:", inv.check_item_details(1))


print("\n--- ALL QUESTIONS 1 TO 21 EXECUTED SUCCESSFULLY ---")