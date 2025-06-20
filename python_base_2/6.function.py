# def greet_user():
#     # Display a simple greeting 
#     print("Hello!")

# greet_user()

# # Passing a simple info to a function 


# '''Note : Here, The variable username in the definition of greet_user() is an example of a parameter, a piece of information the function needs to do its job. The value 'brian' in greet_user('brian') is an example of an argument'''

# def greet_one(username):
#     print(f"Hello, {username.title()}")

# greet_one('brian')

# # PASSING A LIST : 
# def greet_people(names):
#     for name in names:
#         print(f"Hello, {name.title()}")

# usernames = ['brian', 'john', 'bruce', 'tom', 'jack']
# greet_people(usernames)

# PASSING AN ARBITRARY NUMBER OF ARGUMENTS

# def make_pizza(*toppings):
#     for a in toppings:
#         print(f"- {a}")
#     # print(toppings)


# make_pizza('mushroom','cheese','paneer','chilli','green pepper')

# USING ARBITRARY KEYWORD ARGUMENTS :

def build_profiles(first, last, **user_info):
    user_info['first_name'] = first
    user_info['last_name '] = last
    return user_info

user_profile = build_profiles('albert', 'einstein',
location='princeton',
field='physics')

print(user_profile)