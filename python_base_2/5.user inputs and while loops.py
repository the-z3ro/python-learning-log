## Finding even or odd :

# num = int(input("Enter a number : "))

# if num % 2 == 0:
#     print("Number is even")

# else :
#     print("Number is odd")

## Introducing while loops :

# cu_num = 1
# while cu_num <= 5:
#     print(cu_num)
#     cu_num +=1

a = "\nTell me something and I will print it for you, "
a += "type 'quit' to exit. : "

# msg = ""
# while msg != 'quit':
#     msg = input(a)
#     print(msg)

# active = True
# while active:
#     msg = input(a)

#     if msg == 'quit':
#         active = False
#     else :
#         print(msg)

# while True:
#     city = input(a)

#     if city == 'quit':
#         break
#     else :
#         print(city)

num = 0
while num < 10:
    num += 1
    if num % 2 == 0:
        continue
    else :
        print(num)
