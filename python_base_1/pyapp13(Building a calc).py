from calendar import c
from ctypes import cdll


a = input("choose operator : ")
c = int(input("Enter num1 : "))
d = int(input("Enter num2 : "))

if (a=='+'):
    print(c+d)

elif (a=='-'):
    print(c-d)

elif (a=='*'):
    print(c*d)

elif (a=='/'):
    print(c/d)

