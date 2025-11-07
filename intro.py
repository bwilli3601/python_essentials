name = 'John Doe'
age = 25
print('hello world')

# Line 61 of intro.md
# There's a lot more to the print function than first meets the eye. There are four other arguments 
# you can pass to it, so here's the full syntax of the function:

# print(*objects, sep=' ', end='\n', file=sys.stdout, flush=False)

# Please see readme.md for more information on the subsequent lines of code.

print('Footballers:', 'Ronaldo', 'Messi', 'Hazard', 'Kante', 'Okocha') 
# Output: Footballers: Ronaldo Messi Hazard Kante Okocha

print('Footballers:', 'Ronaldo', 'Messi', 'Hazard', 'Kante', 'Okocha', sep=', ')
# Output: Footballers:, Ronaldo, Messi, Hazard, Kante, Okocha

print('Footballers: ' + 'Ronaldo', 'Messi', 'Hazard', 'Kante', 'Okocha', sep=', ')
# Output: Footballers: Ronaldo, Messi, Hazard, Kante, Okocha

print('Footballers:')
print('Ronaldo')
print('Messi')
print('Hazard')
print('Kante')
print('Okocha')

# Output:
    # Footballers:
    # Ronaldo
    # Messi
    # Hazard
    # Kante
    # Okocha

print('Footballers:', end=' ')
print('Ronaldo', end=', ')
print('Messi', end=', ')
print('Hazard', end=', ')
print('Kante', end=', ')
print('Okocha', end='.')

    # Output: Footballers: Ronaldo, Messi, Hazard, Kante, Okocha.

with open('output.txt', 'w') as f:
    print('Hello world!', file=f)

import time

print('Processing...', end=' ', flush=True)
time.sleep(2)
print('Done!')

# Here are the most common data types you'll use in Python:

# Integer: A whole number without decimals, for example, 10 or -5.
my_integer_var = 10
print('Integer:', my_integer_var) # Integer: 10

# Float: A number with a decimal point, like 4.41 or -0.4.
my_float_var = 4.50
print('Float:', my_float_var) # Float: 4.50

# Complex: A number with a real and imaginary part, like 6 + 7j.
my_complex_var = 3 + 4j
print('Complex:', my_complex_var) # Complex: (3+4j)

# String: A sequence of characters enclosed in single or double quotation marks like 'Hello world!'.
my_string_var = 'hello'
print('String:', my_string_var) # String: hello

# Boolean: A true or false type, written as True or False.
my_boolean_var = True
print('Boolean:', my_boolean_var) # Boolean: True

# Set: An unordered collection of unique elements, like {4, 2, 0}.
my_set_var = {7, 5, 8}
print('Set:', my_set_var) # Set: {7, 5, 8}

# Dictionary: A collection of key-value pairs enclosed in curly braces, like {'name': 'John Doe', 'age': 28}.
my_dictionary_var = {'name': 'Alice', 'age': 25}
print('Dictionary:', my_dictionary_var) # Dictionary: {'name': 'Alice', 'age': 25}

# Tuple: An immutable ordered collection, enclosed in brackets, like (7, 8, 4).
my_tuple_var = (7, 5, 8)
print('Tuple:', my_tuple_var) # Tuple: (7, 5, 8)

# Range: A sequence of numbers, often used in loops, for example, range(5).
my_range_var = range(5)
print(my_range_var) # range(0, 5)

# List: An ordered collection of elements that supports different data types.
my_list = [22, 'Hello world', 3.14, True]
print(my_list) # [22, 'Hello world', 3.14, True]

# None: A special value that represents the absence of a value.
my_none_var = None
print('None:', my_none_var) # None: None

greeting = 'hi'
greeting = 'hello'
print(greeting) # hello

greeting[0] = 'H' # TypeError: 'str' object does not support item assignment

nums = [1, 2, 3]
nums[0] = 4

print(nums) # [4, 2, 3]

my_var_1 = 'Hello world'
my_var_2 = 21

print(type(my_var_1)) # <class 'str'>
print(type (my_var_2)) # <class 'int'>

my_integer_var = 10
print('Integer:', my_integer_var, '| Type:', type(my_integer_var))  # Integer: 10 | Type: <class 'int'>

my_float_var = 4.50
print('Float:', my_float_var, '| Type:', type(my_float_var))  # Float: 4.50 | Type: <class 'float'>

my_complex_var = 3 + 4j
print('Complex:', my_complex_var, '| Type:', type(my_complex_var))  # Complex: (3+4j) | Type: <class 'complex'>

my_string_var = 'hello'
print('String:', my_string_var, '| Type:', type(my_string_var))  # String: hello | Type: <class 'str'>

my_boolean_var = True
print('Boolean:', my_boolean_var, '| Type:', type(my_boolean_var))  # Boolean: True | Type: <class 'bool'>

my_set_var = {7, 5, 8}
print('Set:', my_set_var, '| Type:', type(my_set_var))  # Set: {7, 5, 8} | Type: <class 'set'>

my_dictionary_var = {'name': 'Alice', 'age': 25}
print('Dictionary:', my_dictionary_var, '| Type:', type(my_dictionary_var))  # Dictionary: {'name': 'Alice', 'age': 25} | Type: <class 'dict'>

my_tuple_var = (7, 5, 8)
print('Tuple:', my_tuple_var, '| Type:', type(my_tuple_var))  # Tuple: (7, 5, 8) | Type: <class 'tuple'>

my_range_var = range(5)
print('Range:', list(my_range_var), '| Type:', type(my_range_var))  # Range: [0, 1, 2, 3, 4] | Type: <class 'range'>

my_list = [22, 'Hello world', 3.14, True]
print('List:', list(my_list), '| Type:', type(my_list)) # List: [22, 'Hello world', 3.14, True] | Type: <class 'list'>

my_none_var = None
print('None:', my_none_var, '| Type:', type(my_none_var))  # None: None | Type: <class 'NoneType'>

isinstance('Hello world', str) # True
isinstance(True, bool) # True
isinstance(42, int) # True
isinstance('John Doe', int) # False

user_name: str = 'John Doe'
user_age: int = 24

def greet(name: str, age: int) -> str:
        return f'Hello, {name}, age {age}.'

user_name: str = 'John Doe'
user_age: int = 24

print(greet(user_name, user_age)) # Hello, John Doe, age 24.

# Line 297 of intro.md
my_str_1 = 'Hello'
my_str_2 = "World" 

my_str_3 = """Multiline
string"""
my_str_4 = '''Another
multiline
string'''

msg = "It's a sunny day"
quote = 'She said, "Hello World!"'

msg = 'It\'s a sunny day'
quote = "She said, \"Hello!\""

my_str_1 = 'Hello'
my_str_2 = "World"

str_plus_str = my_str_1 + ' ' + my_str_2
print(str_plus_str) # Hello World

name = 'John Doe'
age = 26

name_and_age = name + age
print(name_and_age) # TypeError: can only concatenate str (not "int") to str

name = 'John Doe'
age = 26

name_and_age = name + str(age)
print(name_and_age) # John Doe26

name = 'John Doe'
age = 26

name_and_age = name  # Start with the name
name_and_age += str(age)  # (agument assignment operator) Append the age as string

print(name_and_age)  # John Doe26

name = 'John Doe'
age = 26
name_and_age = f'My name is {name} and I am {age} years old'
print(name_and_age) # My name is John Doe and I am 26 years old

num1 = 5
num2 = 10
print(f'The sum of {num1} and {num2} is {num1 + num2}') # The sum of 5 and 10 is 15

my_str = 'Hello world'
print(len(my_str))  # 11

my_str = "Hello world"

print(my_str[0])  # H
print(my_str[6])  # w

my_str = 'Hello world'
print(my_str[-1])  # d
print(my_str[-2]) # l

my_str = 'Hello world'
print(my_str[1:4]) # ell

my_str = 'Hello world'
print(my_str[:7])  # Hello w

my_str = 'Hello world'
print(my_str[8:])  # rld

my_str = 'Hello world'
print(my_str[:])  # Hello world

my_str = 'Hello world'
print(my_str[0:11:2])  # Hlowrd

my_str = 'Hello world'
print(my_str[::-1]) # dlrow olleH

my_str = 'Hello world'

print('Hello' in my_str)  # True
print('hey' in my_str)    # False
print('hi' in my_str)    # False
print('e' in my_str)  # True
print('f' in my_str)  # False