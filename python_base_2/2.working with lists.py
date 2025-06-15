var = [1,2,3,4,5,6,7,8,9]
for index in var:
    print(index)

for value in range(1,45):
    print(value)

number = list(range(2,11,2))
print(number)

squares = []
for value in range (1, 11):
    square = value ** 2
    squares.append(square)
print(squares)

squares = [value**2 for value in range(1,11)]
print(squares)

# Slicing a list :
player = ['krishna', 'ravan', 'ram', 'laxman', 'sita']
print(player[0:])

# Defining a tuple :
# > If u want to store a single value then also u havevto use a comma after the value, eg-- var = (5,)

dimensions = (200, 50)
print(dimensions[0])
print(dimensions[1])











