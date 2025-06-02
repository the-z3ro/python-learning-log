
is_male = True
is_tall = False

if is_male and is_tall:
    print("You are a tall male")

elif is_male and not(is_tall):
    print("U are a short male")

elif not(is_male) and is_tall:
    print("U r not a male but tall")
else:
    print("U r neither a male nor tall")