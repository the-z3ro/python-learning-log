

lucky_numbers = [42, 8, 13, 17, 21, 30]
friends = ["adi","adi","krishna","annu","jarvis","friday"]
            #0     1      2        3       4        5
# friends[1]="Mike"
# print(friends[1])
# friends.extend(lucky_numbers)
friends.append("ai")
friends.insert(0, "John")
friends.remove("annu")
friends.pop()
# friends.clear()

# print(friends.index("adi"))
friends.sort()
lucky_numbers.sort()
print(friends)
lucky_numbers.reverse()
print(lucky_numbers)
print(friends.count("adi"))
friends2 = friends.copy()