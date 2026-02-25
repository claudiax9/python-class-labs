"""
Write a function that receives a variable number of positional arguments
and a variable number of keyword arguments
and will return the number of positional arguments
whose values can be found among keyword arguments values.
Ex:

my_function(1, 2, 3, 4, x=1, y=2, z=3, w=5) will return returna 3
"""

def my_function(*args,**key_args): # key_args = argumentele x, y, z
    idk = key_args.values() # 1 2 3 5
    suma = sum(1 for arg in args if arg in idk)
    return suma
    # key_arg.values() - valorile arg cu nume


print(my_function(1, 2, 3, 4, x=1, y=2, z=3, w=5))