import pyperclip3

n = input("Enter link here : ")

m = n.replace("\\","/")

pyperclip3.clear()

pyperclip3.copy(m)
