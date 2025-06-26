reader = open('E:/me_personal/E_codes/7.Python_codes/python_base_2/files_and_exceptions/dogs.txt')
try :
    #Further file processing
    print('hi')
finally:
    reader.close()

    # Second way to close the file automatically after use is with statement
    with open('E:/me_personal/E_codes/7.Python_codes/python_base_2/files_and_exceptions/dogs.txt') as read:
        print('done')