import random

# prints a random number between 0 and 1
num = random.random()
print(num)

## The uniform() function is used to generate a floating point
print(random.uniform(1, 10))

# This is to print random integers between in given range
print(random.randint(1, 10))

# prints a random value from the list
list1 = [1, 2, 3, 4, 5, 6]
print(random.choice(list1))

# prints a list of random values from the list
list1 = [1, 2, 3, 4, 5, 6]
print(random.choices(list1, k=10))

# prints a list of random values from the list with different weights
list1 = [1, 2, 3]
print(random.choices(list1, weights=[18, 18, 2], k=38))

# prints a random item from the string
string = "striver"
print(random.choice(string))

# using choice() to generate a random number from a
# given list of numbers.
print("A random number from list is : ", end="")
print(random.choice([1, 4, 8, 10, 3]))
 
# using randrange() to generate in range from 20
# to 50. The last parameter 3 is step size to skip
# three numbers when selecting.
print("A random number from range is : ", end="")
print(random.randrange(20, 50, 3))

# The shuffle() function is used to shuffle a sequence (list)

# declare a list
sample_list = ['A', 'B', 'C', 'D', 'E']
 
print("Original list : ")
print(sample_list)
 
# first shuffle
random.shuffle(sample_list)
print("\nAfter the first shuffle : ")
print(sample_list)
 
# second shuffle
random.shuffle(sample_list)
print("\nAfter the second shuffle : ")
print(sample_list)

deck = list(range(1,30))
random.shuffle(deck)
print(deck)

# To get only unique values from the list, we use sample method

uni_deck = random.sample(deck, k=10)
print(uni_deck)

# seed function is used to save the state of a random function so that it can generate some random numbers in Python on multiple executions of the code on the same machine or on different machines

# using seed() to seed a random number
random.seed(5)
 
# printing mapped random number
print("The mapped random number with 5 is : ", end="")
print(random.random())
 
# using seed() to seed different random number
random.seed(7)
 
# printing mapped random number
print("The mapped random number with 7 is : ", end="")
print(random.random())
 
# using seed() to seed to 5 again
random.seed(5)
 
# printing mapped random number
print("The mapped random number with 5 is : ", end="")
print(random.random())
 
# using seed() to seed to 7 again
random.seed(7)
 
# printing mapped random number
print("The mapped random number with 7 is : ", end="")
print(random.random())



