color = ['red', 'blue', 'black', 'pink', 'white']
print(f"I hav a {color[2].title()} colour mercedes")

# Changing the list ::

bike = ['yamaha', 'honda', 'bently']
print(bike)

bike[0] = 'ducati'
print(bike)

# Adding elements to list ::
# Appending : Inserting at the end of the list 

color = ['red', 'blue', 'black', 'pink', 'white']
color.append('brown')
color.append('sky blue')
print(color)

# Inserting : Adding elements at any given location

color = ['red', 'blue', 'black', 'pink', 'white']
color.insert(3, 'baby blue')
print(color)

# Removing Items 
# using del from location
color = ['red', 'blue', 'black', 'pink', 'white']
del color[0]
print(color)
# using pop
color = ['red', 'blue', 'black', 'pink', 'white']
color.pop()
print(color)

color.pop(0)
print(color)

# using remove from value
color = ['red', 'blue', 'black', 'pink', 'white']
color.remove('black')
print(color)

# Organizing a list
color = ['red', 'blue', 'black', 'pink', 'white']

print(sorted(color))
print(color)
color.sort(reverse=True)
print(color)
color.reverse()
print(color)


# Finding length of a list :
cars = ['bmw', 'audi', 'toyota', 'bently']
print(len(cars))
print(cars.count('audi'))