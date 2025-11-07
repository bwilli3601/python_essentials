# README

Below you will see a brief summary of what is contained within each working file and what the overall objective of that file. In most cases, eacher header will have an associated file that will be labeled in parentheses (e.g. file_name.ipynb).

# Theory- Introduction to Python i

In these lessons, you will learn the fundamentals of Python. You'll learn about variables, data types, operators, control flow, functions, and more.

* What Is Python and What Are Some Common Uses in the Industry?
    * Python is a general-purpose programming language known for its simplicity and ease of use. This ease of use has made Python the most popular programming language in modern times. In 2024, Python officially surpassed JavaScript as the most popular language on GitHub.

    Python is used in many fields like data science and machine learning, web development, scripting and automation, embedded systems, IoT, and much more.

    Python is the main language that most data scientist and machine learning engineers currently use. Libraries like Pandas and Numpy make data analysis less tedious, while others like Tensorflow and Scikit make machine learning and working with AI models much more accessible.

    In web development, Python frameworks like Django, FastAPI, and Flask let developers build scalable and secure backend systems with minimal effort. Many social media platforms like Instagram and Pinterest use Python on the backend.

    Cybersecurity professionals and ethical hackers use Python to detect vulnerabilities like malware and other viruses, build automated security scans, and analyze threats.

    Python runs well on microcomputers like the Raspberry Pi and MicroPython-compatible boards, so you can build all kinds of IoT projects like smart home devices, weather monitoring stations, and more.

    Finally, one of Python's biggest strengths is automation. You can write simple scripts to help you with repetitive tasks like extracting data from spreadsheets, sending emails, and working with files on your local machine.

    Libraries like Selenium and BeautifulSoup also make it easy to interact with websites, so you can scrape public data, automate tasks through a web UI, and even manage cloud deployments for your projects.

    As you can see, Python is a very powerful language, and yet, it's easy to learn. From simple automation scripts to large-scale, industrial-level applications, you can use Python for just about anything.

    Python is a great choice for anyone who wants to learn programming, regardless of what they choose to specialize in later.


* How Do You Install, Configure and Use Python in Your Local Environment?

    * In the last lesson, you learned what Python is and what you can do with it. Now, let's look into how you can set up Python on your local machine.

    * The best way to install Python on Windows and Mac is to download the installer from the official Python website. We'll also go over running Python on Linux later in this lesson.

    * Go to https://www.python.org/ and hover over "Downloads". A modal will appear showing the current version of Python for your operating system (OS).

* How Do You Declare Variables and What Are Naming Conventions to Name Variables?

    * In Python, variables are like a labelled box for storing and referencing data of different types. To declare variables in Python, you assign a value to an identifier with the assignment (=) operator. You don't need to use special keywords like let or const in JavaScript, or char in C#.

    In Python, you just write the name of the variable on the left, followed by the assignment operator, and the value you want to assign the variable on the right. Here's an example of how to declare name and age variables:

    Example Code
    name = 'John Doe'
    age = 25

    In the example above, the variable name holds the value 'John Doe'. This value is a string, which is a series of characters used to represent text. Strings are written with single or double quotes, for example 'Hello' or "Hello". In future lessons, you'll learn more about working with strings in Python.

* How Does the Print Function Work?

    * Every programming language has some way to output data to the terminal with a built-in method, function, property, or keyword. In Python, you can use the print function to print data to the terminal. Let's take a closer look at the print function so you can start using it with confidence.

    One of the first things you do when you're learning any programming language is to write a simple Hello world! program. You can do that really easily in Python with just the print function.

    To do that, you just need to put the string Hello world! in between the opening and closing parentheses you use to call the print function:

    print('Hello world!') # Hello world!

    There's a lot more to the print function than first meets the eye. There are four other arguments you can pass to it, so here's the full syntax of the function:

    print(*objects, sep=' ', end='\n', file=sys.stdout, flush=False)

    Note that each of the arguments must be separated by a comma, otherwise you'll get a syntax error. Here are more details about each argument:

    objects: The data you want to print. The * sign means that you can print multiple things to the terminal by passing in multiple objects (in other words, strings, variables, numbers, and so on) separated by commas.

    sep=' ': The separator between the objects. This defaults to a single space character (' ').
    end='\n': What to print at the end of the object. This defaults to a new line character ('\n').
    file=sys.stdout: Determines where to send the output. The default is the terminal, but it can be a file.
    flush=False: Determines whether to show the output data right away. The default is False, which means Python may wait before displaying the output.
    You might be wondering how the other arguments outside of object are useful. Let's take a look at some common use cases.

    If you print multiple things at once, they're just separated by spaces by default. For example:

    print('Footballers:', 'Ronaldo', 'Messi', 'Hazard', 'Kante', 'Okocha')

    Output: Footballers: Ronaldo Messi Hazard Kante Okocha

    But you can use another separator of your choice with the sep argument:

    print('Footballers:', 'Ronaldo', 'Messi', 'Hazard', 'Kante', 'Okocha', sep=', ')

    Output: Footballers:, Ronaldo, Messi, Hazard, Kante, Okocha

    In this example, you passed a comma followed by a single space character to sep. But the comma in front of the first value, Footballers: doesn't make sense, right?

    To get rid of that comma, you can move the space to the Footballers: string directly, and use a plus sign (+):

    print('Footballers: ' + 'Ronaldo', 'Messi', 'Hazard', 'Kante', 'Okocha', sep=', ')

    Output: Footballers: Ronaldo, Messi, Hazard, Kante, Okocha

    This is called string concatenation, which is when you combine multiple strings into one. In this case, you're combing the strings Footballers: and Ronaldo first, resulting in Footballers: Ronaldo, before printing everything to the terminal.

    You'll learn more about string concatenation in future lessons.

    The end parameter lets you avoid a common issue with the print function, where it automatically  prints a new line when you have multiple of it. Here's an example:

    The end parameter lets you modify the ending of the output. By default, the end character is a newline character (\n), which is helpful in most cases.

    But what if you call print multiple times in a row?

    print('Footballers:')
    print('Ronaldo')
    print('Messi')
    print('Hazard')
    print('Kante')
    print('Okocha')

    /# Output:
    /# Footballers:
    /# Ronaldo
    /# Messi
    /# Hazard
    /# Kante
    /# Okocha

    To avoid this common issue, you can specify a different value for the end argument:

    print('Footballers:', end=' ')
    print('Ronaldo', end=', ')
    print('Messi', end=', ')
    print('Hazard', end=', ')
    print('Kante', end=', ')
    print('Okocha', end='.')

    /# Output: Footballers: Ronaldo, Messi, Hazard, Kante, Okocha.
    How cool is that?

    Here's how you can use the file argument to write the output of the print function to a separate file:

    with open('output.txt', 'w') as f:
   print('Hello world!', file=f)

    This will print the text Hello world! into a file named output.txt. If the file doesn't exist, it will be automatically created. You will learn more about how working with the filesystem in future lessons.

    The last argument of the print function we showed in its basic syntax is flush. When set to True, it immediately shows what you want to print instead of waiting for a short time.

    The last argument is flush. When this is set to True, whatever you're outputting is shown immediately rather than waiting for potential delays in the program's execution:

    import time

    print('Processing...', end=' ', flush=True)
    time.sleep(2)
    print('Done!')

    In this case, the Processing… text immediately appears in the terminal, then time.sleep(2) delays the Done text from appearing for 2 seconds. This makes flush a great tool for displaying progress bars and loading text.

    And that's how the print function works!

* What Are Common Data Types in Python and How Do You Get the Type of a Variable?

    Python is a dynamically-typed language like JavaScript, meaning you don't need to explicitly declare types for variables. The language knows what data type a variable is based on what you assign to it.

    Here are some examples:

    name = 'John Doe' # Python knows this is a string
    age = 25 # Python knows this is an integer

    This is in contrast to some statically-typed languages like C#, Java, and C++, where you have to declare types with variables, like this:

    string name = 'John Doe'
    int age = 25

    The dynamic-typing nature of Python makes coding really fast and more flexible, but it can lead to unexpected bugs because type errors are detected only when a program runs, not when the program compiles.

    Here are the most common data types you'll use in Python:

    Integer: A whole number without decimals, for example, 10 or -5.
    my_integer_var = 10
    print('Integer:', my_integer_var) # Integer: 10
    Float: A number with a decimal point, like 4.41 or -0.4.
    my_float_var = 4.50
    print('Float:', my_float_var) # Float: 4.50
    Complex: A number with a real and imaginary part, like 6 + 7j.
    my_complex_var = 3 + 4j
    print('Complex:', my_complex_var) # Complex: (3+4j)
    String: A sequence of characters enclosed in single or double quotation marks like 'Hello world!'.
    my_string_var = 'hello'
    print('String:', my_string_var) # String: hello
    Boolean: A true or false type, written as True or False.
    my_boolean_var = True
    print('Boolean:', my_boolean_var) # Boolean: True
    Set: An unordered collection of unique elements, like {4, 2, 0}.
    my_set_var = {7, 5, 8}
    print('Set:', my_set_var) # Set: {7, 5, 8}
    Dictionary: A collection of key-value pairs enclosed in curly braces, like {'name': 'John Doe', 'age': 28}.
    my_dictionary_var = {'name': 'Alice', 'age': 25}
    print('Dictionary:', my_dictionary_var) # Dictionary: {'name': 'Alice', 'age': 25}
    Tuple: An immutable ordered collection, enclosed in brackets, like (7, 8, 4).
    my_tuple_var = (7, 5, 8)
    print('Tuple:', my_tuple_var) # Tuple: (7, 5, 8)
    Range: A sequence of numbers, often used in loops, for example, range(5).
    my_range_var = range(5)
    print(my_range_var) # range(0, 5)
    List: An ordered collection of elements that supports different data types.
    my_list = [22, 'Hello world', 3.14, True]
    print(my_list) # [22, 'Hello world', 3.14, True]
    None: A special value that represents the absence of a value.
    my_none_var = None
    print('None:', my_none_var) # None: None

    Many other programming languages group data types broadly as either primitive or reference types. Primitive types are simple and immutable, meaning they can't be changed once declared. Reference types can hold multiple values, and are either mutable or immutable. But Python doesn't draw a hard line between those two groups. Instead, all data gets treated as objects, and some objects are immutable while others are mutable.

    Immutable data types can't be modified or altered once they're declared. You can point their variables at something new, which is called reassignment, but you can't change the original object itself by adding, removing, or replacing any of its elements. Examples of immutable data types in Python are string, integer, float, boolean, tuple, and range.

    Here's an example showing that, while you can reassign a different string to a variable, direct modification of a string isn't allowed because strings are immutable:

    greeting = 'hi'
    greeting = 'hello'
    print(greeting) # hello

    greeting[0] = 'H' # TypeError: 'str' object does not support item assignment

    On the other hand, you can change mutable types without giving them a new name. You can add, remove, or update items right where they live. Examples are a list and a dictionary.

    Here's an example of updating an element in a list:

    nums = [1, 2, 3]
    nums[0] = 4

    print(nums) # [4, 2, 3]
    To get the data type of a variable, you can use the type() function:

    my_var_1 = 'Hello world'
    my_var_2 = 21

    print(type(my_var_1)) # <class 'str'>
    print(type (my_var_2)) # <class 'int'>
    And here's are all the data types covered in this lesson, along with their types in the terminal:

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

    Another way to check the type of a variable is to use the built-in isinstance() function, which checks if a variable matches a specific data type.

    isinstance() takes in an object and the type you want to check it against, then returns a boolean. Here are some examples:

    isinstance('Hello world', str) # True
    isinstance(True, bool) # True
    isinstance(42, int) # True
    isinstance('John Doe', int) # False

    Although Python is dynamically typed, you can still add type hints. These are optional signals that tell other developers what the data type of a variable or function is expected to be. Here's a quick example for variable types:

    user_name: str = 'John Doe'
    user_age: int = 24

    Here's another example showing hints for function parameters and a return type:

    def greet(name: str, age: int) -> str:
        return f'Hello, {name}, age {age}.'

    And here's a combination of the two:

    def greet(name: str, age: int) -> str:
        return f'Hello, {name}, age {age}.'

    user_name: str = 'John Doe'
    user_age: int = 24

    print(greet(user_name, user_age)) # Hello, John Doe, age 24.

    Note that, unlike TypeScript which enforces types at compile time, Python just uses these hints for static analysis, documentation, and editor support, not for enforcing types during runtime. This can help developers catch bugs early and improve code readability, especially in large projects.

* How Do You Work With Strings?

    A string is a sequence of characters surrounded by either single or double quotation marks. In some programming languages, characters surrounded by single quotes are treated differently than characters surrounded by double quotes, but in Python, they're treated equally. So, you can use either when working with strings. Here are some examples of strings:

    my_str_1 = 'Hello'
    my_str_2 = "World"

    If you need a multi-line string, you can use triple double quotes or single quotes:

    my_str_3 = """Multiline
    string"""
    my_str_4 = '''Another
    multiline
    string'''

    If your string contains either single or double quotation marks, then you have two options:

    Use the opposite kind of quotes. That is, if your string contains single quotes, use double quotes to wrap the string, and vice versa:

    msg = "It's a sunny day"
    quote = 'She said, "Hello World!"'

    Escape the single or double quotation mark in the string with a backslash (\). With this method, you can use either single or double quotation marks to wrap the string itself:

    msg = 'It\'s a sunny day'
    quote = "She said, \"Hello!\""

    You can also combine multiple strings together with the plus (+) operator. This process is called string concatenation. Here's how to concatenate two strings with the plus operator:

    my_str_1 = 'Hello'
    my_str_2 = "World"

    str_plus_str = my_str_1 + ' ' + my_str_2
    print(str_plus_str) # Hello World

    But note that this only works with strings. If you try to concatenate a string with a number, you'll get a TypeError:

    name = 'John Doe'
    age = 26

    name_and_age = name + age
    print(name_and_age) # TypeError: can only concatenate str (not "int") to str

    This happens because Python does not automatically convert other data types like integers into strings when you concatenate them. Python requires all elements to be strings before it can concatenate them. To fix that, you can convert the number into a string with the built-in str() function:

    name = 'John Doe'
    age = 26

    name_and_age = name + str(age)
    print(name_and_age) # John Doe26

    You can also use the augmented assignment operator for concatenation. This is represented by a plus and equals sign (+=), and performs both concatenation and assignment in one step. Here's it in action:

    name = 'John Doe'
    age = 26

    name_and_age = name  # Start with the name
    name_and_age += str(age)  # Append the age as string

    print(name_and_age)  # John Doe26

    Apart from regular strings, Python also has a category of string called f-strings, which is short for formatted string literals. It allows you to handle interpolation and also do some concatenation with a compact and readable syntax.

    F-strings start with f (either lowercase or uppercase) before the quotes, and allow you to embed variables or expressions inside replacement fields indicated by curly braces ({}). Here's an example:

    name = 'John Doe'
    age = 26
    name_and_age = f'My name is {name} and I am {age} years old'
    print(name_and_age) # My name is John Doe and I am 26 years old

    num1 = 5
    num2 = 10
    print(f'The sum of {num1} and {num2} is {num1 + num2}') # The sum of 5 and 10 is 15

    Now that you've learned about string concatenation and f-strings, let's look at how you can get the length of a string and work with the individual characters in a string, a process called indexing. To get the length of a string, you can use the built-in len() function. Here's an example:

    my_str = 'Hello world'
    print(len(my_str))  # 11

    Now onto indexing. Each character in a string has a position called an index. The index is zero-based, meaning that the index of the first character of a string is 0, the index of the second character is 1, and so on. To access a character by its index, you use square brackets ([]) with the index of the character you want to access inside. Here are some examples:

    my_str = "Hello world"

    print(my_str[0])  # H
    print(my_str[6])  # w

    Negative indexing is also allowed, so you can get the last character of any string with -1, the second-to-last character with -2, and so on:

    my_str = 'Hello world'
    print(my_str[-1])  # d
    print(my_str[-2]) # l

    Now that you're familiar with indexing, let's take things a bit further with string slicing. String slicing lets you extract a portion of a string or work with only a specific part of it. Here's the basic syntax:

    string[start:stop]

    If you want to extract characters from a certain index to another, you just separate the start and stop indices with a colon:

    my_str = 'Hello world'
    print(my_str[1:4]) # ell

    Note that the stop index is non-inclusive, so [1:4] just extracted the characters from index 1, and up to, but not including, the character at index 4.

    You can also omit the start and stop indices, and Python will default to 0 or the end of the string, respectively. For example, here's what happens if you omit the start index:

    my_str = 'Hello world'
    print(my_str[:7])  # Hello w

    This extracts everything from index 0 up to (but not including), the character at index 7. And here's what happens if you omit the stop index:

    my_str = 'Hello world'
    print(my_str[8:])  # rld

    This extracts everything from the character at index 8 until the end of the string.

    You can also omit both the start and stop indices, which will extract the whole string:

    my_str = 'Hello world'
    print(my_str[:])  # Hello world

    Apart from the start and stop indices, there's also an optional step parameter, which is used to specify the increment between each index in the slice.

    Here's the syntax for that:

    string[start:stop:step]
    In the example below, the slicing starts at index 0, stops before 11, and extracts every second character:

    my_str = 'Hello world'
    print(my_str[0:11:2])  # Hlowrd

    A helpful trick you can do with the step parameter is to reverse a string by setting step to -1, and leaving start and stop blank:

    my_str = 'Hello world'
    print(my_str[::-1]) # dlrow olleH

    It can also be helpful to check if a character or set of characters exist in a string before slicing it. To do that, Python provides the in operator, which returns a boolean that specifies whether the character or characters exist in the string or not.

    Here are some examples:

    my_str = 'Hello world'

    print('Hello' in my_str)  # True
    print('hey' in my_str)    # False
    print('hi' in my_str)    # False
    print('e' in my_str)  # True
    print('f' in my_str)  # False

* What Are Some Common String Methods?

* How Do You Work With Integers and Floating Point Numbers?

* How Do Augmented Assignments Work?

* How Do Functions Work in Python?

* What Is Scope in Python and How Does It Work?

* How Do Conditional Statements and Logical Operators Work?

* What Are Truthy and Falsy Values, and How Do Boolean Operators and Short-Circuiting Work?