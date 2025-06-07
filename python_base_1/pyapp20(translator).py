# zen language

# vowel -> m

def translate(phrase):
    translation = ""
    for index in phrase:
        if index.lower() in "aeiou":
            if index.isupper():
                translation = translation + "M"
            else:
                translation = translation + "m"


        else:
            translation = translation + index
    return translation 

print(translate(input("Enter a phrase : ")))