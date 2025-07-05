'''
LEGB
Local, Enclosing, Global and Built-in
'''

'''
Local : variable inside a function is local, it doesn't cahnges the variable outside(global variable), {to affect the global variable we use <global var>}
Enclosing : in nested functions the variable in the parent function of any functions takes the second priority after local variable, {to affect the enclosing variable we use <nonlocal var>}
Global : variable that is defined outside every function, it takes the third priority
Built-in : at last python checks it's built-in module eg, min, max, etc...
'''
import builtins

x = 'global x'

def min():
    pass

# m = min([2, 4, 5, 6, 7, 8, 9,]) 
# print(m)

def test(z):
    # global x
    x = 'local x'
    # print(x)
    print(z)


test('local z')
# print(z)

def outer():
    x = 'outer x'

    def inner():
        nonlocal x
        x = 'inner x'
        print(x)

    inner()
    print(x)

outer()