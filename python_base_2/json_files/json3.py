import json
filename = 'numbers.json'

with open(filename) as f:
    num = json.load(f)
    num.append(19)

with open(filename, 'w') as w:
    json.dump(num, w)
 
print(type(num))
print(num)
