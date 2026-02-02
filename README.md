# Chapter 1 (refer to Ch1-Exercises.py for work)
## Exercise 1.9.1
#### 1.9.1.1 Why is the value of `7 ^ 2` equal to `5`?
The `^` is the binary bitwise XOR operator, also known as an exclusive OR, meaning only one side can be true for the output to be true.
To understand the results of the expression `7 ^ 2`, the numbers must be converted from decimal (base 10) to binary (base 2).
`7` turns into `111` and `2` turns into `010`

The XOR operation is applied on the one's place, then the two's place, then the four's place, and so on.

One's place: `1 XOR 0 = 1`

Two's place: `1 XOR 1 = 0`

Four's place: `1 XOR 0 = 1`

Combining the results gives `101`, which is `5` in decimal notation.

#### 1.9.1.2 What is the order of operations in Python?
The order of operations in Python follows PEMDAS, meaning expressions encapsulated in parentheses are calculated first before applying operations from the outside. 
The next operation that occurs are exponents, then multiplication and division (in no order), then addition and subtraction (in no order). 
While adhering to this order, expressions are calculated from left to right.

#### 1.9.1.3 What are the arguments of the round function? How can pi be rounded to three decimal places?
The round function takes two arguments, the float to be rounded and (optionally) the decimal place to round it to.
To round to three decimal places, one should write `round(x, 3)`, where `x` is a float variable to be rounded.

#### 1.9.1.4 What is the modulus operator in Python?
The modulus operator `%` does division and returns the remainder. 
For example, the expression `7 % 4` returns `3`, as `7 / 4 = 1` with remainder `3`.

## Exercise 1.9.2 What does round function do if a number ends in `0.5`?
The `round()` function by default rounds a float to the nearest even integer, meaning 0.5 will be rounded to zero.

## Exercise 1.9.3 
#### Exercise 1.9.3.1 What happens if you put a plus sign before a number? What about `2++2`? 
`+2` results in `2` and `2++2` results in `4`. Adding more plus signs to the expression still adds the two numbers together.
Further exploration reveals that `2--2 = 4`, `2---2 = 0`, and `2+-+2 = 0`. If the number of minus signs is even, the expression conducts addition. If it is odd, it is subtraction.
If there are any minus signs in the expression, no amount of plus signs change the result.

#### Exercise 1.9.3.2 What happens if you have two values with no operator between then, like `4 2`?
This expression results in a syntax error, as can be seen in the image below.
![EX-1-9-3-2.png](Screenshots/EX-1-9-3-2.png)

#### Exercise 1.9.3.3 If you call a function like `round(42.5)`, what happens if you leave out one or both parentheses?
When failing to include both parentheses:

![EX-1-9-3-3-none.png](Screenshots/EX-1-9-3-3-none.png)

When failing to include the right parentheses:

![EX-1-9-3-3-right.png](Screenshots/EX-1-9-3-3-right.png)

When failing to include the left parentheses:

![EX-1-9-3-3-left.png](Screenshots/EX-1-9-3-3-left.png)

## Exercise 1.9.3.4 What is the type of the value of the following expressions? Make your best guess for each one, and then use `type` to find out.
* [x] `765` is an integer
* [x] `2.718` is a float
* [x] `'2 pi'` is a string
* [x] `abs(-7)` is an integer
* [x] `abs(-7.0)` is a float
* [x] `abs` is a method
* [ ] `int` is a method
* [ ] `type` is a method

I incorrectly identified `int` and `type` and basically got `abs` right. 
* `abs` is a 'builtin_function_or_method'
* `int` is a type
* `type` is a type

## Exercise 1.9.5
#### Exercise 1.9.5.1 How many seconds are there in 42 minutes 42 seconds?
2562 seconds

#### Exercise 1.9.5.2 How many miles are there in 10 kilometers?
6.21 miles

#### Exercise 1.9.5.3 If you run a 10 kilometer race in 42 minutes and 42 seconds, what is your average pace in seconds per mile?
412.48 seconds per mile

#### Exercise 1.9.5.4 What is your average pace in minutes and seconds per mile?
6 minutes and 52.48 seconds per mile

#### Exercise 1.9.5.5 What is your average speed in miles per hour?
8.73 miles per hour


# Chapter 2 (refer to Ch2-Exercises.py for work)
## Exercise 2.11.1
#### Exercise 2.11.1.1 Why is class a keyword? Why can't variable names be keywords?
The `class` keyword is used to create classes, which are blueprints for creating objects. 
Because it is important for object-oriented programming, repurposing `class` to be a variable would cause errors when creating classes.
This applies to other keywords. If one attempts to use the keyword as intended after using it as a variable, the interpreter will still think of it as a variable.

#### Exercise 2.11.1.2 Why is it bad to use int, float, and str as variable names?
If these are used as variable names, the following error occurs:

![EX-2-11-1-2.png](Screenshots/EX-2-11-1-2.png)

#### Exercise 2.11.1.3 What are the built-in functions in Python?
Functions are like tiny programs that can be called from within the program to do specific tasks.
Functions can be written by the user in their program, or they can use built-in functions that Python provides by default.
In addition to built-in functions, one can get more pre-built functions by including modules containing functions.
The built-in functions that have already been introduced include:
* `abs()`
* `float()`
* `input()`
* `int()`
* `len()`
* `pow()`
* `print()`
* `round()`
* `str()`
* `type()`

The entire list of built-in functions can be seen [here](https://docs.python.org/3/library/functions.html).

#### Exercise 2.11.1.4 What variables and functions are in the math module? Other than math, what modules are considered core to Python?
The functions and constants already introduced from the math module include:
* `pow()`
* `sqrt()`
* `sin()`
* `cos()`
* `pi`

A complete list of functions and constants provided by the math module can be seen [here](https://docs.python.org/3/library/math.html).

Besides `math`, other modules already introduced include `numpy` and `matplotlib`.
A complete list of core Python modules can be seen [here](https://docs.python.org/3/py-modindex.html).

## Exercise 2.11.2
#### Exercise 2.11.2.1 We've seen that `n = 17` is legal. What about `17 = n`?
Assigning `n` to `17` produces a syntax error as seen in the image below:

![EX-2-11-2-1.png](Screenshots/EX-2-11-2-1.png)

#### Exercise 2.11.2.2 How about `x = y = 1`?
This does not produce a syntax error and instead creates two variables `x` and `y` and assigns the integer value `1` to both.

![EX-2-11-2-2.png](Screenshots/EX-2-11-2-2.png)

#### Exercise 2.11.2.3 What happens if you put a semi-colon at the end of a Python statement?
The line runs as if there was no semi-colon there. 
PyCharm simply puts out a warning prompting the user to remove it.

![EX-2-11-2-3.png](Screenshots/EX-2-11-2-3.png)

#### Exercise 2.11.2.4 What if you put a period at the end of a statement?
Unlike the semi-colon, adding a period at the end of a statement results in a syntax error.

![EX-2-11-2-4.png](Screenshots/EX-2-11-2-4.png)

#### Exercise 2.11.2.5 What happens if you spell the name of a module wrong and try to import `maath`?
PyCharm identifies `maath` as an error and states that there is no module with that name.
However, the program does run, but exits with code 1 as opposed to code 0.

![EX-2-11-2-5.png](Screenshots/EX-2-11-2-5.png)

## Exercise 2.11.3
#### Exercise 2.11.3.1 What is the volume of a sphere with radius 5? 
Context: Start with a variable named `radius` and then assign the result to a variable named `volume`. Display the result. Add comments to indicate that `radius` is in centimeters and `volume` in cubic centimeters.

The volume of a sphere with a radius of 5 centimeters is 104.72 cubic centimeters.

#### Exercise 2.11.3.2 Show that for any `x`, `cos(x)**2 + sin(x)**2 = 1`. Let's see if it's true for a specific value of x like 42.
Context: Create a variable named `x` with this value. Then use `math.cos` and `math.sin` to compute the sine and cosine of x, and the sum of their squares. The result should be close to 1 (due to floating point arithmetic).

The result is 1 (1.0 when not converted to integer). Check work in Ch2-Exercises.py

#### Exercise 2.11.3.3 What is `math.e`?
Context: Compute `e**2` three ways. You might notice that the last result is slightly different from the other two. See if you can find out which is correct.
* Use `math.e` and the exponentiation operator `**`
* Use `math.pow` to raise `math.e` to the power of `2`
* Use `math.exp`, which takes an argument a value, `x`, and computes `e**x`

The result of the three can be seen below:

![EX-2-11-3-3.png](Screenshots/EX-2-11-3-3.png)

`math.exp(2)` shows the same thing as the first two, except with less decimal places.
Squaring e on Microsoft's Calculator app for Windows results in `7.389056098930650227230427460575`.
Notice `math.exp(2)` is actually more accurate than the other two techniques.