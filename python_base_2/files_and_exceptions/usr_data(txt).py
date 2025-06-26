import datetime
import time

date01 = datetime.datetime.now().strftime("%d %B %Y")
time01 = time.strftime("%I:%M %p")

with open('basic_data.txt', 'a') as writ:
    a = input("Name : ")
    b = input("Age : ")
    c = input("Score : ")

    writ.write("\n")
    writ.write("\n")
    writ.write("[")
    writ.write(f"Date : {date01}, Time : {time01}")
    writ.write("]")
    writ.write("\n")
    writ.write("{\n")
    writ.write(f"Name : {a}\n")
    writ.write(f"Age : {b}\n")
    writ.write(f"Score : {c}\n")
    writ.write("}")
