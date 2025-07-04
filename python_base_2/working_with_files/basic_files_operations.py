# File Objects

'''
r	open file for reading (default)
w	open file for writing, truncating the file first
x	create a new file and open it for writing
a	Open for writing, append to the end of the file if it exists already
t	Text mode (the default), can be used in combination with rwxa
b	Binary mode (as opposed to text mode), can be used in combination with rwxa
+	open a disk file for updating (reading and writing)
'''

# General way to open a file (Not Recommended)
'''f = open('text1.txt', 'r')

print(f.name)
print(f.mode)

f.close()'''

# Using context manager (RECOMMENDED)
with open('text1.txt', 'r') as fa:
    # f_contents = fa.read() # Reads whole file at once
    # f_characters = fa.read(100) # Reads only 100 characters from beg
    # f_lines = fa.readlines() # Returns a list containing each line
    # f_line = fa.readline() # Reads a single line in one go
    # print(f_contents)
    # print(f_line, end='')

    # for line in fa:
    #     print(line, end='') # Prints everyline one by one

    # char_to_read = 10
    # f_content01 = fa.read(char_to_read)

    # print(fa.tell())

    # while len(f_content01) > 0:
    #     print(f_content01, end='-')
    #     f_content01 = fa.read(char_to_read)

    pass

print(fa.closed) # Checks if a file is closed or not