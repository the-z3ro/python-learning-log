# How Python lambdas came to be
# How lambdas compare with regular function objects
# How to write lambda functions
# Which functions in the Python standard library leverage lambdas
# When to use or avoid Python lambda functions

# Python lambdas are little, anonymous functions, subject to a more restrictive but more concise syntax than regular Python functions.

def identity(x):
    return x

# above code can be written as :
lambda x: x

# The keyword: lambda
# A bound variable: x
# A body: x

#(down) examples of lambda code :

print((lambda x: x + 1)(2)) # in this code 2 is argument passed to lambda function

#(down) Same thing can also be done as :

add_one = lambda x: x + 1
print(add_one(2))

# (down) writting full_name

ful_nam = lambda first, last: f"Full name : {first} {last}"
print(ful_nam("Brian","Mills"))

# (down) good example

lambda_func = lambda x, func : x + func(x)
a = lambda_func(2, lambda x : x * x)
print(a)