# Decorators

# # This is known as closure property...
# def outer_fxn(msg):
#     def inner_fxn():
#         print(msg)
#     return inner_fxn

# a = outer_fxn('hi')
# b = outer_fxn('bye')
# a()
# b()

def decorator_fxn(original_fxn):
    def wrapper_fxn():
        print(f'a wrapper code is added before display {original_fxn.__name__}')
        return original_fxn()
    return wrapper_fxn

@decorator_fxn
def display():
    print('Display function ran')

display()

# decorated_display = decorator_fxn(display)
# decorated_display()
# instead of above code we can use @decorator_fxn
    