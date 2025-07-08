# ------------------------------------------Lesson 1------------------------------------------
# Python Object-Oriented Programming

# Data and functions that is attributed with the specific class are called attributes and functions
# Class is bascically a blueprint for creating instances   
# Each unique employee that we create using Employee() class will be an instance of the class
class Employee:
    pass

emp_1 = Employee() # This is instance of class Employee()
emp_2 = Employee()

print(emp_1)
print(emp_2)

#  Instance variable contains data that is unique to each instance
emp_1.first = 'Tony'
emp_1.last = 'Stark'
emp_1.email = 'tony.stark@example.com'
emp_1.pay = 50000

emp_2.first = 'Chris'
emp_2.last = 'Evans'
emp_2.email = 'chris.evans@example.com'
emp_2.pay = 40000

print(emp_1.email)
print(emp_2.email)

# ------------------------------------------Lesson 2------------------------------------------
# A better way to do the lesson 1 thing

class Employee():


    def __init__(self, first, last, pay):
        # Note 1: Here, self is instance, thing to note is u can rename 'self' to anything u want but by convention we write it self
        # Note 2: It can also be written as self.fname = first, here first after '=' is argument but .first is instance variable
        self.first = first 
        self.last = last
        self.pay = pay
        self.email = first + '.' + last + '@example.com'
        
    #  Note 3: Each method(function) within the class automatically takes the instance as the first argument 
    def fullname(self):
        return '{} {}'.format(self.first, self.last)

emp_1 = Employee('Tony', 'Stark', 5000) # Here the instance 'self' is passed automatically as emp_1, so we pass remaining arguments in the class
emp_2 = Employee('Test', 'User', 6000)

print(emp_1.fullname()) # Here we are using paranthesis because fullname() is a method inside a class
print(Employee.fullname(emp_1)) # this will print the same thing as above, but here we need to pass the argument in the method