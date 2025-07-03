import json

in1 = input("in : ")
out1 = input("out : ")

with open("dust.json", "r") as reader:
    a = reader.read()
    b = json.loads(a)
    # print(type(b))
    b[in1]=out1
    c = json.dumps(b, indent=4)

with open("dust.json", "w") as writer:
    writer.write(c)