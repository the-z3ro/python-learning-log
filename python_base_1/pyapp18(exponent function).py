

# print(2**3)
a = int(input("base : "))
b = int(input("power : "))

def raise_to_power(base_num, power_num):
    result = 1
    for index in range(power_num):
        result = result * base_num
    return result


print(f"{a} to the power {b} is {raise_to_power(a, b)}.")
