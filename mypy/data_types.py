import math
# string data type

#literal assignment
first = 'Jeremiah'
last = 'Oluwaseun'

# print((first))
# print(last)

#constructor function

# pizza = str('Pepperoni')
# print(pizza)
# print(type(pizza))
# print(type(pizza) == str)
# print(isinstance(pizza, str))

#Concatenation
fullname = first + ' ' + last
print(fullname)

fullname += '!'
print(fullname)

#Casting a number to a string
decade = str(1780)
print(type(decade))
print(decade)

statement = ' i love programming from the  ' + decade + 's.'
print(statement)


#Mulitple lines
multiline = '''
Hello mr patrick.
It is a beautiful day.
                             Hope you are doing well.
'''
print(multiline)


# Escaping special characters
sentence = 'I\'m going to work!\n\nwhere\'s this\\going to take me?'
print(sentence)

# String Methods
print(fullname)
print(fullname.upper())
print(fullname.lower())


print(multiline.title())
print(multiline.replace('Hello', 'Hi'))
print(multiline.splitlines())

print(len(multiline))
multiline += "                                  "
multiline = "                  " + multiline
print(len(multiline))

print(len(multiline.strip()))
print(len(multiline.lstrip()))
print(len(multiline.rstrip()))

print("")

# Build a menu
title = " menu.".upper()
print(title.center(20, '='))
print('1. Pizza'.ljust(20, '*')+ ' $4.99'.rjust(20))
print('1. Burger'.ljust(20, '*')+ ' $1.99'.rjust(20))
print('1. Shawarma'.ljust(20, '*')+ ' $5.99'.rjust(20))

# String index values
print(first[1])
print(first[-1])
print(first[1:-1])
print(first[1:])

# Some method s return Boolean data types
print(first.startswith('J'))
print(first.endswith('h'))
print(first.isalpha())
print(first.isdigit())
print(first.islower())
print(first.isupper())
print(first.istitle())
print(first.isspace())
print(first.isprintable())
print(first.isidentifier())


# Boolean data type
myvalue = True
x = bool(False)
print(type(myvalue))
print(type(x))
print(isinstance(myvalue, bool))
print(isinstance(x, bool))
print(myvalue)

# Numeric data types

# integer
age = 25
print(type(age))
real_age = float(age)
print(type(real_age))
print(isinstance(real_age, float))
print(isinstance(age, int))
print(real_age)

# float type
pi = 3.14
y = int(2.15)
print(type(pi))
print(pi)

# complex type
complex_number = 2 + 3j
print(type(complex_number))
print(complex_number)
print(complex_number.real)
print(complex_number.imag)
print(complex_number.conjugate())
print(complex_number * complex_number)
print(complex_number ** 2)
print(complex_number ** 3)
print(complex_number ** 4)
print(complex_number ** 5)


# Built-in functions
print(abs(-5))
print(round(3.14))
print(round(3.14, 1))

#import math

print(math.pi)
print(math.sqrt(16))
print(math.ceil(pi))
print(math.floor(pi))