print("Exercise 1.9.1.1 -----------------------------------------------") # Exercise 1.9.1.1
print(f"7 ^ 0 = {7 ^ 0}") # 111 XOR 000 is 111 (7)
print(f"7 ^ 1 = {7 ^ 1}") # 111 XOR 001 is 110 (6)
print(f"7 ^ 2 = {7 ^ 2}") # 111 XOR 010 is 101 (5)
print(f"7 ^ 3 = {7 ^ 3}") # 111 XOR 011 is 100 (4)
print(f"7 ^ 4 = {7 ^ 4}") # 111 XOR 100 is 011 (3)
print(f"7 ^ 5 = {7 ^ 5}") # 111 XOR 101 is 010 (2)
print(f"7 ^ 6 = {7 ^ 6}") # 111 XOR 110 is 001 (1)
print(f"7 ^ 7 = {7 ^ 7}") # 111 XOR 111 is 000 (0)
print(f"7 ^ 8 = {7 ^ 8}") # 0111 XOR 1000 is 1111 (15)
print(f"7 ^ 19 = {7 ^ 19}") # 00111 XOR 10011 is 10100 (20)

print("Exercise 1.9.1.2 -----------------------------------------------") # Exercise 1.9.1.2
print(f"5 - 2**2 / 3 = {5 - 2**2 / 3}") # Result of 2**2 is divided by 3, then subtracted into 5
print(f"(5 - 2)**2 / 3 = {(5 - 2)**2 / 3}") # Result of 5 - 2 is squared, then divided by 3
print(f"5 - 2**(2 / 3) = {5 - 2**(2 / 3)}") # 2 is raised to the result of 2 / 3, then subtracted into 5
print(f"(5 - 2**2) / 3 = {(5 - 2**2) / 3}") # Result of 2**2 is subtracted into 5, then divided by 3

print("Exercise 1.9.1.3 -----------------------------------------------") # Exercise 1.9.1.3
from math import pi
print(f"Without any rounding, pi = {pi}")
print(f"round(pi) returns {round(pi)}") # Round to the nearest integer
print(f"round(pi, 1) returns {round(pi, 1)}") # Rounds to the nearest tenths place
print(f"round(pi, 2) returns {round(pi, 3)}") # Rounds to the third decimal place

print("Exercise 1.9.1.4 -----------------------------------------------") # Exercise 1.9.1.4
print(f"25 % 5 = {25 % 5}") # 25 / 5 = 5 with remainder 0
print(f"25 % 6 = {25 % 6}") # 25 / 6 = 4 with remainder 1
print(f"51 % 7 = {51 % 7}") # 51 / 7 = 7 with remainder 2

print("Exercise 1.9.2 -------------------------------------------------") # Exercise 1.9.2
print(f"0.5 rounds to {round(0.5)}") # Rounds down, result is even (0)
print(f"1.5 rounds to {round(1.5)}") # Rounds up, result is even (2)
print(f"2.5 rounds to {round(2.5)}") # Rounds down, result is even (2)
print(f"3.5 rounds to {round(3.5)}") # Rounds up, result is even (4)

print("Exercise 1.9.3.1 -----------------------------------------------") # Exercise 1.9.3.1
print(f"-2 = {-2}") # Prints -2
print(f"+2 = {+2}") # Prints 2
print(f"2++2 = {2++2}") # Prints 4 (addition)
print(f"2+++2 = {2+++2}") # Prints 4 (addition)
print(f"2+++++++++2 = {2+++++++++2}") # Prints 4 (addition)
print(f"2+-+2 = {2+-+2}") # Prints 0 (subtraction)
print(f"2--2 = {2--2}") # Prints 4 (addition)
print(f"2---2 = {2---2}") # Prints 0 (subtraction)

print("Exercise 1.9.3.2 -----------------------------------------------") # Exercise 1.9.3.2
# Uncomment the line below to view the syntax error
#print(f"4 2 results in {4 2}")

print("Exercise 1.9.3.3 -----------------------------------------------") # Exercise 1.9.3.3
# Uncomment one of the lines below to view the syntax errors
#print(f"round42.5 results in {round42.5}")
#print(f"round(42.5 results in {round(42.5}")
#print(f"round42.5) results in {round42.5)}")

print("Exercise 1.9.4 -------------------------------------------------") # Exercise 1.9.4
print(f"type(765) returns {type(765)}") # returns <class 'int'>
print(f"type(2.718) returns {type(2.718)}") # returns <class 'float'>
print(f"type('2 pi') returns {type('2 pi')}") # returns <class 'str'>
print(f"type(abs(-7)) returns {type(abs(-7))}") # returns <class 'int'>
print(f"type(abs(-7.0)) returns {type(abs(-7.0))}") # returns <class 'float'>
print(f"type(abs) returns {type(abs)}") # returns <class 'builtin_function_or_method'>
print(f"type(int) returns {type(int)}") # returns <class 'type'>
print(f"type(type) returns {type(type)}") # returns <class 'type'>

print("Exercise 1.9.5.1 -------------------------------------------------") # Exercise 1.9.5.1
seconds = 42 * 60 + 42
print(f"There are {round(seconds, 2)} seconds in 42m 42s") # 2562 seconds

print("Exercise 1.9.5.2 -------------------------------------------------") # Exercise 1.9.5.2
miles = 10 / 1.61
print(f"There are {round(miles, 2)} miles in 10km") # 6.21 miles

print("Exercise 1.9.5.3 -------------------------------------------------") # Exercise 1.9.5.3
seconds_per_mile = seconds / miles
print(f"The average pace when running 10km in 42 minutes and 42 seconds is "
      f"{round(seconds_per_mile, 2)} seconds per mile") # 412.48 seconds per mile

print("Exercise 1.9.5.4 -------------------------------------------------") # Exercise 1.9.5.4
minutes_in_mile = seconds_per_mile // 60
seconds_in_mile = seconds_per_mile % 60
print(f"The average pace above means one mile is done in "
      f"{int(minutes_in_mile)} minutes and "
      f"{round(seconds_in_mile, 2)} seconds") # 6 minutes 52.48 seconds

print("Exercise 1.9.5.5 -------------------------------------------------") # Exercise 1.9.5.5
hours = seconds / 60**2
miles_per_hour = miles / hours
print(f"The average speed is {round(miles_per_hour, 2)} miles per hour") # 8.73 miles per hour