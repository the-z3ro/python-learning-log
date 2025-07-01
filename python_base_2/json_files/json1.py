import json

# JSON LOADS
data = '{"var1":"Brian", "var2":25}'
print(type(data))

parsed = json.loads(data)
print(type(parsed))

# JSON DUMPS    

data2 = {
    "company_name" : "Macrobots",
    "cars":['bmw','audi','mercedes','ferrari'],
    "fridge":('roti', 11)
}

jscomp = json.dumps(data2)
print(jscomp)