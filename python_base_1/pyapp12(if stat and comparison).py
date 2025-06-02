
def max_num(num1, num2, num3):
    if num1>=num2 and num2>=num3:
        return num1
        # print(f"{num1} is the greatest number")

    elif num2>=num1 and num2>=num3:
        return num2
       # print(f"{num2} is the greatest number")
    else :
        return num3
       # print(f"{num3} is the greatest number")

a = int(input("Any number : "))
b = int(input("Any number : "))
c = int(input("Any number : "))
print("Max number is : " + str(max_num(a, b, c)))
