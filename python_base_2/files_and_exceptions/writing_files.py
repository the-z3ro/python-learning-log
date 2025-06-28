file = 'E:/me_personal/E_codes/7.Python_codes/python_base_2/files_and_exceptions/dogs.txt'

with open(file, 'r') as reader:
    dogs = reader.readlines()

with open(file, 'w') as writer:
    # Alternatively you could use
    # writer.writelines(reversed(dogs))

    # Write the dog breeds to the file in reversed order
    for breed in reversed(dogs):
        writer.write(breed)