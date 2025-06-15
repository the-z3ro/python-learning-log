
cars = ['audi', 'bmw', 'subaru', 'toyota']

for car in cars:
    if car == "bmw":
        print(car.title())

    else:
        print(car)

bam_user = ['andrew', 'zodiac', 'jeffrey', 'bob', 'sam']
user = 'eshu'
if user not in bam_user:
    print(f"{user.title()}, you can post a response if u wish")

# Using if statement with lists :

list1 = ['ram','shyam','babu','rao']
for index in list1:
    if index == 'ram':
        print(f"{index} is currently unavailable")
    else :
        print(f"We are sending {index}, as servicemen.")
