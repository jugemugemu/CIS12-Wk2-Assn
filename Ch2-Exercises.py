print("Exercise 2.11.1.2 -----------------------------------------------") # Exercise 2.11.1.2
# Uncomment all the lines below to see what happens (this is technically not a multi-line comment)
"""
print(f"int(2.5) normally results in {int(2.5)}")
int = 1
print(f"After assigning 1 to int, printing int results in a {int}")
print(f"Doing int(2.5) again results in a type error. {int(2.5)}")
"""

print("Exercise 2.11.2.1 -----------------------------------------------") # Exercise 2.11.2.1
n = 17 # legal
# Uncomment the line below to view the syntax error
#17 = n

print("Exercise 2.11.2.2 -----------------------------------------------") # Exercise 2.11.2.2
x = y = 1 # legal
print(f"x = {x}") # equals 1
print(f"y = {y}") # equals 1

print("Exercise 2.11.2.3 -----------------------------------------------") # Exercise 2.11.2.3
hello = "Hello World!";
print(hello);
print("The semi-colon is not a syntax error???");

print("Exercise 2.11.2.4 -----------------------------------------------") # Exercise 2.11.2.4
# Uncomment the line below to view the resulting syntax error
#hello_again = "Hello World!".

print("Exercise 2.11.2.5 -----------------------------------------------") # Exercise 2.11.2.5
# Uncomment the line below to see the program run and exit with code 1
#import maath

print("Exercise 2.11.3.1 -----------------------------------------------") # Exercise 2.11.3.1
import math

radius = 5 # centimeters
volume = 4 / 3 * math.pi * radius**2 # cubic centimeters

print(f"A sphere with a radius of {radius} centimeters is {round(volume, 2)} cubic centimeters")

print("Exercise 2.11.3.2 -----------------------------------------------") # Exercise 2.11.3.2
x = 42
pyth_identity = math.sin(x)**2 + math.cos(x)**2

print(f"With x = {x}, the result of the expression sin(x)**2 + cos(x)**2 results in "
      f"{int(pyth_identity)}") # results in 1 (1.0 if not converted to integer)

print("Exercise 2.11.3.3 -----------------------------------------------") # Exercise 2.11.3.3
print(f"math.e**2 = {math.e**2}") # results in 7.3890560989306495
print(f"math.pow(math.e, 2) returns {math.pow(math.e,2)}") # results in 7.3890560989306495
print(f"math.exp(2) returns {math.exp(2)}") # results in 7.38905609893065
print(f"Windows Calculator returns 7.389056098930650227230427460575")