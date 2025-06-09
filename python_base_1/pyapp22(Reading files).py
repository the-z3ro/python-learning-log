
demo_file = open("demo.txt", "r")

for index in demo_file.readlines():
    print(index)
demo_file.close()
