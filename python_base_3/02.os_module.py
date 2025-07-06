import os
from datetime import datetime

print(dir(os)) # This is to get all the attributes and methods that we have access to within os module

print(os.getcwd())  # checks the current path
os.chdir('M:\demo_dir') # changes the current path
print(os.listdir()) # List elements in a current directory
os.mkdir('dir_3') # creates a directory
os.makedirs('dir_1/sub_dir_1/demo_1') # it can even create sub-directory 
os.removedirs('dir_3/demo') # it can remove sub-directories
os.rmdir('dir_2') # removes a directory
os.system('echo hello > demo.txt') # helps to run a cmd command
os.rename('demon.txt', 'demon101.txt')  # renames a file or folder
os.rename('dir_1_0', 'dir_1_new')

a = os.stat('demo.txt') # it gets some info of the file
# here st_size = (size of file in bytes)
'''
st_mtime = last time the file's content were changed
st_atime = last time the file was accessed
st_ctime = last time the file's inode was changed (eg. permission changed, file renamed, etc...)

// These are timestamps - signed 32bit ints
'''

a_mtime = os.stat('demo.txt').st_mtime
print(datetime.fromtimestamp(a_mtime)) # this is the way to get human readable time from timestamps


# os.walk helps us get tree of a directory
for dirpath, dirnames, filenames in os.walk('M:/'):
    print('Current paths:', dirpath)
    print('Directories:', dirnames)
    print('Files:', filenames)
    print()

c = os.environ.get('HOMEDRIVE')
file_path = os.path.join('M:\demo_dir', 'text.txt') # it helps to join two paths
print(file_path)

print(os.path.basename('/user/temp/demo.txt')) # gives file name of path
print(os.path.dirname('/user/temp/demo.txt')) # gives directory name of path
print(os.path.split('/user/temp/demo.txt')) # gives both file name and directory name
print(os.path.splitext('/user/temp/demo.txt')) # splits path and extension
print(os.path.exists('/user/temp/demo.txt')) # tells if the path exists
print(os.path.isdir('/user/temp/demo.txt')) # tells if its directory
print(os.path.isfile('/user/temp/demo')) # tells if its file


