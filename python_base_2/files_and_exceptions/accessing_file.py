'''
'r'	Open for reading (default)
'w'	Open for writing, truncating (overwriting) the file first
'a' open for appending the file 
'rb' or 'wb'	Open in binary mode (read/write using byte data)
'''

# Reading and writing opened file :

file = 'dogs.txt'

with open(file, 'r') as reader:
    # file_data = reader.read() 
    ## Read & print the first 5 characters of the line 5 times
    # print(reader.readline(5)) 

    m = reader.readlines() # Returns a list object
    print(m[0])

    # Iterating over each line :

    # method 1
    # while m != '': # end of file is empty string
    #     print(m, end='')
    #     m = reader.readline()

    # method 2
    # for line in reader.readlines():
    #     print(line, end='')

    # method 3
    # for line in reader:
    #     print(line, end='')