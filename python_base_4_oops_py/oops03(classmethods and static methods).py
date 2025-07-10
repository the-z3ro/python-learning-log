class Employee():

    num_of_emps = 0
    raise_amount = 1.04 

    def __init__(self, first, last, pay):
        self.first = first 
        self.last = last
        self.pay = pay
        self.email = first + '.' + last + '@example.com'

        Employee.num_of_emps += 1

    def fullname(self):
        return '{} {}'.format(self.first, self.last)
    
    def apply_raise(self):
        self.pay = int(self.pay * self.raise_amount) 
        
    @classmethod
    def set_raise_amount(cls, amount):
        cls.raise_amount = amount

emp_1 = Employee('Tony', 'Stark', 5000) 
emp_2 = Employee('Test', 'User', 6000)

Employee.set_raise_amount(10)
# print(Employee.raise_amount)
# print(emp_1.raise_amount)
# print(emp_2.raise_amount)

# Creating a new employee with string

emp_str_1 = 'John-Doe-500'
emp_str_2 = 'Brian-Mills-600'
emp_str_3 = 'Robert-Downey-700'

first, last, pay = emp_str_1.split('-')
new_emp_1 = Employee(first, last, pay)
print(new_emp_1.email)