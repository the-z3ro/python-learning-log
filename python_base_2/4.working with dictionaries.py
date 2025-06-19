# # Looping through a dictionary 
# # Looping through all key-value pairs

# user_0 = {
#     'username':'efermi',
#     'first':'enrico',
#     'last':'fermi'
# }


# for key, value in user_0.items():
#     print(f"\nKey : {key}")
#     print(f"Value : {value}")

# favorite_languages = {
#  'jen': 'python',
#  'sarah': 'c',
#  'edward': 'ruby',
#  'phil': 'python',
#  }



# for name, language in favorite_languages.items():

#     print(f"{name.title()}'s favourite book is {language.title()}")

# for name in favorite_languages.keys():
#     print(name.title())

# for language in set(favorite_languages.values()):
#     print(language.title())

# for name in sorted(favorite_languages.keys()):
#     print(name.title())


## Dictionary in dictionary :

database_0 = {
    'emusk':{
    'first':'Elon',
    'last':'Musk',
    'work':'businessman'
    },
    'ntesla':{
    'first':'Nikola',
    'last':'Tesla',
    'work':'Scientist'
    },
    'aeinstein':{
    'first':'Albert',
    'last':'Einstein',
    'work':'Politician'
    }
}

for user, detail in database_0.items():
    print(f"\nUsername : {user}")
    print(f"Full Name : {detail['first']} {detail['last']}")
    print(f"His job : {detail['work']}")












