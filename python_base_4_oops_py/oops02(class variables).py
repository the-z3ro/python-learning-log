class Employee():

    num_of_emps = 0
    raise_amount = 1.04 # Class variable

    def __init__(self, first, last, pay):
        self.first = first 
        self.last = last
        self.pay = pay
        self.email = first + '.' + last + '@example.com'

        Employee.num_of_emps += 1

    def fullname(self):
        return '{} {}'.format(self.first, self.last)
    
    def apply_raise(self):
        # self.pay = int(self.pay * 1.04)
        self.pay = int(self.pay * self.raise_amount) # or we can access it with <Employee.raise_amount>
        # Note : here if we use <self.raise_amount> then we get the ability to change the raise amount for every single instance

emp_1 = Employee('Tony', 'Stark', 5000) 
emp_2 = Employee('Test', 'User', 6000)

#  Note : when we try to get an attibute from an instance then it first checks if that instance contains that attribute, but if it doesn't then it checks that if the class contains that attributes


print(Employee.raise_amount)
print(emp_1.raise_amount)
print(emp_2.raise_amount)

# Here is something we can do to find location of that attribute

print(emp_1.__dict__)
print(Employee.__dict__)

Employee.raise_amount = 1.05

print(Employee.raise_amount)
print(emp_1.raise_amount)
print(emp_2.raise_amount)

#  In the above code the amount changed for every instance

emp_1.raise_amount = 2

# But here the amount only changed for emp_1, bcz it created an attribute for itself

print(emp_1.__dict__)
print(Employee.raise_amount)
print(emp_1.raise_amount)
print(emp_2.raise_amount)

print(Employee.num_of_emps)