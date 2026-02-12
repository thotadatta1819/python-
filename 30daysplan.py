# day 1 installation and print hello world
# day2 variables variables ,data types,types
# variable:A variable is like a container that stores data.
'''
x=5
name="datta"
height=5.8
weight=49
age=24
print(x, type(x))
print(name, type(name))
print(height, type(height))
print(weight, type(weight))
print(age, type(age))
'''

#data types :Variables can store data of different types, and different types can do different things.
#A data type is the category or type of data a variable can hold.
'''
int   7,9,18,-5,-9,-18...     whole numbers 
float  2.35,1.45,-3.56...     decimal numbers
string  'datta','ntr','bob'...  text/string data
bool    True,False,              bool values
complex   3+ij,-4+9j.....        complex values 
'''
'''
x=10
y=-20
name='datta'
hero='bob'
z=3.5
k=-2.90
t=bool(9)
f=bool(0)
i=bool()
p=3+2j
d=-2+5j
print(x,type(x))
print(y,type(y))
print(name,type(name))
print(hero,type(hero))
print(z,type(z))
print(k,type(k))
print(t,type(t))
print(f,type(f))
print(i,type(i))
print(p,type(p))
print(d,type(d))
'''
# type:type() tells you the data type of a variable.
#type() is a built-in Python function that tells you the data type of a variable or value.
'''
x = 100
print(type(x))  
name = "Datta"
print(type(name))  
pi = 3.14
print(type(pi))
a = 10             
b = 3.14           
c = "Python"       
d = True          
e = False
print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))  
'''
# practise some more 
'''
variable creation
Create a variable called age and store your age in it.
Create a variable name and store your name.
Create a float variable height and a float weight.
Create a boolean variable is_learning with value True.
'''
'''
age=24
name='datta'
height=5.8
weight=49.085
'''
'''
Part 2: Use type() Function
Print the type of age, name, height, weight, and is_learning using type().
'''
'''
print(age,type(age))
print(name,type(name))
print(height,type(height))
print(weight,type(weight))
'''
'''
Part 3: Practice with bool() Conversion
Convert the following to boolean and print their value and type:
'''
'''
bool(0)
bool(5)
bool("")
bool("python")
bool([])
bool([1, 2, 3])

print(bool(0),type(bool(0)))
print(bool(5),type(bool(5)))
print(bool(""),type(bool("")))
print(bool("python"),type(bool("python")))
print(bool([]),type(bool([])))
print(bool([1, 2, 3]),type(bool([1, 2, 3])))
'''
'''
Part 4: Complex Numbers
Create two complex number variables:
a = 3 + 2j
b = -1 + 0j
Print their type and values.
'''
'''
a = 3 + 2j
b = -1 + 0j
print(a,type(a))
print(b,type(b))
'''
'''
 Identify the Data Type
What will be the output of:

python
Copy
Edit
'''
'''
x = 5.0
y = "5.0"
z = True
print(type(x))  # float
print(type(y))  # string
print(type(z)) # bool
'''
'''
x = 5.0
y = "5.0"
z = True
print(x,type(x))  
print(y,type(y))  
print(z,type(z)) 
'''
'''
Create three variables:
a = "100", b = 50, c = 3.5
Convert a to integer and add to b.
Multiply the result by c.
Print the final result and its type.
'''
'''
a="100"
b=50
c=3.5
a=int(a)
b=a+b
b=b*c
print('final output is:',b)
'''
'''
x = [1, 2, 3]
y = (1, 2, 3)
z = {1, 2, 3}
d = {'a': 1, 'b': 2}

print(x,type(x))
print(y,type(y))
print(z,type(z))
print(d,type(d))
'''
'''
x = "True"
print(bool(x))
'''
'''
print(bool(0))
print(bool(None))
print(bool(""))
print(bool(" "))
print(bool([]))
print(bool([0]))
'''
'''
marks = "0"

if marks:
    print("Passed")
else:
    print("Failed")

 '''
 
'''
age = "25"
height = "5.7"
weight = "60"

age=int(age)
height=float(height)* 0.3048 
weight=float(weight)

bmi=weight/(height*height)
bmi=60/(1.73736 * 1.73736)
print("BMI:",bmi)
'''
'''
a = "5"
b = 3
print(a * b) 
'''
'''
value = "10"

# Check and convert step by step
if isinstance(value, str):
    value = int(value)       # "10" → 10
elif isinstance(value, int):
    value = float(value)     # 10 → 10.0
elif isinstance(value, float):
    value = str(value)       # 10.0 → "10.0"

# Final value and type
print("Final value:", value)
print("Type:", type(value)) 
'''
'''
value=10
print("Is it a string?", isinstance(value, str))       # ❌ False

# Is it a number? (int or float)
print("Is it a number?", isinstance(value, (int, float)))  # ✅ True

# Is it complex?
print("Is it complex?", isinstance(value, complex))    # ❌ False
'''
#day3 operators Operators are used to perform operations on variables and values.
# Arithmetic Operators Used for basic mathematical operations.
'''
a = 10
b = 3
print(a + b)   
print(a - b)   
print(a * b)   
print(a / b)  
print(a // b)  
print(a % b)   
print(a ** b) 
'''
# Comparison (Relational) Operators Used to compare two values and return True or False.  
'''
x = 7
y = 10
print(x == y)   
print(x != y)   
print(x < y)  
print(x >= y) 
'''
# Logical Operators Used to combine multiple conditions.
'''
x = 5
print(x > 3 and x < 10)  
print(x < 3 or x > 10)   
print(not(x > 3))   
'''
#Assignment Operators Used to assign values to variables and update them.    
'''
a = 10
a1=a 
a1+= 5 
a2=a 
a2*= 2  
a3=a
a3 -= 10  
a4=a 
a4/= 2  
print(a)
print(a1)
print(a2)
print(a3)
print(a4)
'''
#practice some more 
'''
x = 15
y=4
print(x//y)
print(x%y)
print(2 ** 3)
a = 7 
b = 3  
print(a > 5 and b < 5)
n = 20
n+=5
n-=3
n*=2
n/=3
print(n)
x = 10 
print(not(x > 5 and x < 15))
a = 12
print(a % 5)
print( a // 5)
'''
'''
x = 7          
x + 5          
y = 12 + 5    
x += 5         
x = x + 3      
x * 2          
x = x * 2 
print(x)
print(y)  
'''
'''
x = 4
x *= (3 + 2)
print(x)
a = 10
b = 5
c = 3
result = a > b and not (c > a or b < c)
print(result)
x = 8
x = x + x // 3
x %= 7
print(x)
x = 2
y = 3
z = 4
x += y * z - x
print(x)
n = 50
n //= 4
n **= 2
n %= 10
print(n)
a = 6
b = 2
c = 3
print(not (a % b == 0 and c * 2 > a))
x = 7
y = 5
x += y
y *= x
print(x, y)
x = 9
y = 2
z = x % y
x //= z + 1
print(x)
x = 3
x += 2
x *= x
x -= 5
x %= 6
print(x)
a = 12
b = 4
c = 2
print((a / b) == (a // b + c - 1))
'''
#day4:Input/Output using input(), print() and format strings
#input() FunctionUsed to take user input. By default, input is always taken as a string.
'''
name = input("Enter your name: ")
print("Hello", name)
age = input("Enter your age: ")
print("Your age is", age,' years old')
print(type(age))
age = int(input("Enter your age: "))
pi = float(input("Enter value of pi: "))
'''
#print() Function:Used to display output to the screen.
'''
print("Hello World")
print("Sum is", 5 + 3)
print("Hi", "Datta", sep="-", )
'''
#Format Strings (f-strings / format())
#Used to insert variables into strings cleanly.
# fstring
'''
name = "Datta"
age = 25
print(f"My name is {name} and I am {age} years old.")
#.format
name = "Datta"
age = 25
print("My name is {} and I am {} years old.".format(name, age))'
'''
# practise some more
'''
name = input("What is your name? ")
print("Welcome", name)
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print(f"Sum of {a} and {b} is {a + b}")
radius = float(input("Enter radius: "))
area = 3.14 * radius * radius
print(f"Area of circle is: {area}")
'''
'''
name=(input('enter your name:'))
age=int(input(' enter ypur age:'))
print(f"hello {name},your ageis {age} old!")

a=int(input('enter a first number:'))
b=int(input('enter a second number:'))
print(f"sum is{a+b},product is {a*b},differenece is {a-b},division is {a/b}")
'''
'''
length = int(input("Enter a value: "))
width = int(input("Enter a value: "))
area = length * width
print(f"The area of the rectangle is {area}")
'''
'''
# fahrenheit calculation fahrenheit = celsius * 9/5 + 32
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = celsius * 9/5 + 32
print(f"Temperature in Fahrenheit is {fahrenheit}")

# celsius calculation celsius = (fahrenheit - 32) * 5/9
fahrenheit = float(input("Enter temperature in Fahrenheit: "))
celsius = (fahrenheit - 32) * 5/9
print(f"Temperature in Celsius is {celsius}")
'''
'''
a=int(input('enter a first subject:'))
b=int(input('enter a second subject:'))
c=int(input('enter a third subject:'))
total=a+b+c
average=a+b+c/3
print(f"total is:{total}")
print(f"average is:{average}")
'''
'''
firstname=input(' enter a first name:')
lastname=input('enter a last name:')
fullname=firstname+' '+lastname
fullname=fullname.upper()
print(fullname)
'''
#Type Conversion: Type Conversion is the process of converting the value of one data type to another.
# Implicit Conversion – Python does it automatically
#Explicit Conversion – You do it manually using functions like int(), float(), str(), etc.
'''
a = 10        # int
b = 2.5       # float
result = a + b
print(result)         # 12.5
print(type(result))   # <class 'float'>
'''
'''
 2. Explicit Conversion (Type Casting)
You manually convert using:
int() → converts to integer
float() → converts to float
str() → converts to string
bool() → converts to boolean
'''
'''
x = "100"
y = int(x)     # convert string to int
print(y + 20)  # 120
print(type(y))
a = 5
b = str(a)
print(b + "0") # "50" (string)
print(type(b))
'''
'''
age=input('enter a age:')
age=int(age)
age=age+5
print('age is:',age)
'''
'''
mark1=input('enter a 1st marks:')
mark2=input('enter a 2nd marks: ')
mark3=input('enter a 3rd marks:')
mark1 = float(mark1)
mark2 = float(mark2)
mark3 = float(mark3)
total=mark1+mark2+mark3
print('total is:',total)
'''
'''
a=float(input('enter a value:'))
b=float(input('enter a value:'))
print(f"add them:{a+b}")
c=int(a+b)
print(c)
'''
'''
a=True
a = int(a)
print(a)
'''
'''
number=int(input('enter a numberr:'))
number=str(number)
length=len(number)
print(length)
'''
'''
d=float(input('enter a number:'))
d=int(d)
print(d)
'''
'''
x=int(input('enter a value:'))
x=bool(x)
print(x)
'''
'''
number = input("Enter a number: ")  # By default, input gives string
print("Before conversion:", number, type(number))  # Shows <class 'str'>

number = int(number)  # Explicit type conversion to integer
print("After conversion:", number, type(number))  
'''
'''
x=input('enter a value:')
y=input('enter a vlaue:')
print(f"adding both is {x+y}")
x=int(x)
y=int(y)
c=x+y
print(c)
'''
'''
name = input("Enter your name: ")
age = input("Enter your age: ")

age = int(age)  # Convert string to int
future_age = age + 5

print(f"Hello {name}, in 5 years you will be {future_age} years old.")
'''
#day5 String Operations:1.  String Indexing Every character in a string has an index (position).Python indexing starts at 0.
'''
text = "hello"
print(text[0])   
print(text[1])   
print(text[-1]) 
'''
# String Slicing:You can get parts (substrings) of a string using slicing: string[start:stop:step]
'''
name = "datta"
print(name[0:3])  
print(name[1:])    
print(name[:4])   
print(name[::-1])  
'''
#String Immutability:You cannot change characters in a string like text[0] = "H" — strings are immutable.
'''
name = "datta"
# name[0] = "D" not acccepts bcz string cannot change value immutable 
name = "Datta" 
print(name)
'''
'''
name=input('enter a name:')
print(f"first character {name[0]} last character {name[-1]}")
x="hello world"
print(x[::-1])
'''
'''
x="pythonprogramming"
part1=(x[:6])
part2=(x[6:])
print(f'"{part1} and {part2}"')
print(f'"{part1}" and "{part2}"')
print(f"{part1} and {part2}")
'''
'''
x='banana'
print(x.count("a"))
'''
'''
x="python is easy"
print(x.replace("easy", '"easy" with "fun"'))
'''
'''
text = input("Enter a string: ")   
reversed_text = text[::-1]          
if text == reversed_text:
    print("It is a palindrome.")
else:
    print("It is not a palindrome.")
'''
'''
x = " Datta P "
x = x.strip().upper()
print(x)  # Output: DATTA P 
'''
'''
x = " Datta P "
x = x.replace(" ", "").upper()
print(x) 
'''
'''
x=input('enter a value:')
x=x.strip().split()
x=".".join([word[0].upper() for word in x])
print(x)
'''
'''
x=input('enter a value:')
vowels='aeiouAEIOU'
count=0
for char in x:
    if char in vowels:
        count+=1
print('vowels is:',count)        
'''
'''
x=input('enter a value:')
vowels='aeiouAEIOU'
result=''
for char in x:
    if char not in vowels:
        result+=char
print('string without vowels:',result)
'''
#day8:statements if if_else if_elif_else nested_if 
#Conditional statements allow you to make decisions in your code. They help your program choose what to do based on conditions (True/False).
#if Statement:Used to execute a block of code only if the condition is True.
#if condition:
    # code runs if condition is True
'''    
age = 20
if age >= 18:
    print("You are an adult")
#if-else Statement:Provides two paths – if the condition is True, run one block; else, run another block.
#if condition:
    # if true
#else:
    # if false
marks = 40
if marks >= 35:
    print("Pass")
else:
    print("Fail")
'''
# if-elif-else (Ladder):Used when you have multiple conditions to check one by one.
'''
if condition1:
    # block1
elif condition2:
    # block2
elif condition3:
    # block3
else:
    # if all above fail
'''
'''
score = 75
if score >= 90:
    print("Grade A")
elif score >= 75:
    print("Grade B")
elif score >= 60:
    print("Grade C")
else:
    print("Fail")   
'''     
# Nested if:An if statement inside another if or else block.
'''
if condition1:
    if condition2:
        # nested if block
    else:
        # nested else block
else:
    # outer else block
'''
'''
age = 17
citizen = True

if age >= 18:
    if citizen:
        print("Eligible to vote")
    else:
        print("Not a citizen")
else:
    print("Not eligible to vote")  
''' 
''' 
age=17 
citizen=True            
if age >= 18:
    if citizen:
        print("Eligible to vote")
    else:
        print("Not a citizen") 
'''
'''
age = 17
citizen = True

if age >= 18 and citizen:
    print("Eligible to vote")
elif age >= 18 and not citizen:
    print("Not a citizen")
elif age < 18 and not citizen:
    print("Not a citizen and underage")
else:
    print("Not eligible to vote")   
'''
'''
number=int(input('enter a number:'))
if number <0:
    print('negative number')
elif number >0:
    print('positive number')
else:
    print('zero')  
'''
'''
num1=int(input('enter a number:'))
num2=int(input('enter a number:'))
num3=int(input('enter a number:'))
if num1 >= num2 and num1>=num3:
    print('num1 is largest')
elif num2>=num3 and num2>=num1:
    print('num2 is largest')
else:
    print('num3 is largest') 
'''
'''
year=int(input('enter a year:'))
if year % 4==0 and year % 100!=0 or year % 400==0:
    print('leap year')
else:
    print('not a leap year')   
'''
'''
char=input('enter a char:').lower()
vowel='aeiou'
if char in vowel:
    print('vowel')
else:
    print('consonant')
'''
'''
units=int(input('enter a units:'))
if units <=50:
    bill=units*2
elif units <=150:
    bill=50*2+((units-50)*3) 
elif units <=250:
    bill=50*2+100*3+((units-150)*5)
else:
    bill=50*2+100*3+100*5+((units-250)*8)   
print('electricity bill:',bill)    
'''
'''
salary=int(input('enter a salary:'))
experience=int(input('enter a experience:'))
if experience>=5:
    bonus=salary*0.05
    totalsalary=salary+bonus
    print('bonus is:',bonus)
    print('total salary is:',totalsalary)
else:
    print('no bonus')
'''
'''
age=int(input('enter a age:'))
weight=float(input('enter a weight:'))
if age>=18 and weight>=50:
    print('donate blood')
else:
    print('not donate blood')
'''
'''
side1=int(input('enter a side1 value:'))
side2=int(input('enter a side1 value:'))
side3=int(input('enter a side1 value:'))
if side1==side2 and side2==side3 and side3==side1:
    print('all sides are equal equilateral triangle')
elif side1==side2 or side2==side3 or side3==side1:
    print('two sides are equal isocels triangle')  
else:
    print('no sides are equal scalene') 
'''

#day9: while loop – Repeats as long as a condition is True
'''
count = 1
while count <= 5:
    print("Count:", count)
    count += 1
'''
#for loop – Used to loop over a sequence (like list, string, range)
'''
for i in range(1, 6):
    print("Number:", i)
'''
#break – Stops the loop immediately
'''
for i in range(1, 10):
    if i == 5:
        break
    print(i)
'''
#continue – Skips the current iteration and continues to next
'''
for i in range(1, 6):
    if i == 3:
        continue
    print(i)
'''        

'''
i=1
while i <=5:
    print(i)
    i=i+1
'''
'''
for i in range(1,11):
    print(i)   
'''
'''
for i in range(1,5):
    if i ==4:
        break
    print(i)
'''
'''
for i in range(1,8):
    if i == 5:
        continue
    print(i)
'''
'''
for i in range(1,5):
    if i==3:
        pass
    print(i)
'''
'''
for i in range(1,11):
    if i %2!=0:
        continue
    print(i)
'''
'''
for i in range(1,11):
    if i % 7==0:
        break
    print(i)
'''
'''
i=10
while i>=1:
    print(i)
    i=i-1
'''
'''

num=int(input('enter a nuber:'))
count=0
while num>0:
    num=num//10
    count=count+1
print('total digits:',count)    
'''
'''
x=input('enter a value:')
vowel='aeiouAEIOU'
for char in x:
    if char in vowel:
         print('yes')
         break
else:
    print('not found')        
'''
'''
def check_age(age):
    if age < 18:
        print('too young')
    if age == 18:
        pass
    if age > 18:
        print('eligible')  
age=int(input('enter a age:'))
check_age(age)  
'''
'''
x = input("Enter a string: ")

for char in x:
    if char == " ":
        continue  # Skip spaces
    print(char,end=' ')         
'''
'''
while True:
    num=int(input('enter a number:' ))
    if num ==-1:
        break
    print(num)
'''
'''
for i in range(1, 11):
    if i == 6:
        continue
    print(i)
'''
'''
while True:
    num=int(input('enter a number from 1to3:'))
    if num==1:
        print('start')
    if num==2:
        print('exit')
        break
    if num==3:
        pass
    else:
        print('invalid')
''' 
#day10: range() Function range() is used to generate a sequence of numbers. It is commonly used with loops.
'''
range(stop)               # 0 to stop-1
range(start, stop)        # start to stop-1
range(start, stop, step)  
'''
'''
for i in range(5):
    print(i)  # 0 1 2 3 4

for i in range(1, 6):
    print(i)  # 1 2 3 4 5

for i in range(2, 10, 2):
    print(i)  # 2 4 6 8

for i in range(10, 0, -2):
    print(i)     # 10 8 6 4 2
'''
#enumerate() Function:enumerate() gives both index and value while looping over a sequence (like a list or string).
#for index, value in enumerate(sequence):
'''
fruits = ['apple', 'banana', 'cherry']
for index, fruit in enumerate(fruits):
    print(index, fruit)
'''
#Nested Loops:When a loop runs inside another loop.
'''
for i in range(1, 4):        # Outer loop
    for j in range(1, 4):    # Inner loop
        print(i, j)            
'''
#List Comprehension:Short way to create lists using a loop in one line.
#[expression for item in iterable if condition]
'''
squares = [x*x for x in range(1, 6)] 
print(squares)
even = [x for x in range(10) if x % 2 == 0]
print(even)
chars = [ch for ch in "python"] 
print(chars)
'''
'''
for i in range(1,21):
    print(i)
'''
'''
for i in range(10,31,2):
    print(i)
'''
'''
for i in range(10,-1,-1):
    print(i)
'''
'''
x='learning'
for index, char in enumerate(x):
    print(index,char)
'''
'''
names=['datta','karun','yogi','bala','kittu']
for index,name in enumerate(names):
    print(index,name)
'''
'''
for i in range(1,5):
    for j in range(i):
        print('*',end=' ')
    print()   
'''
'''
for i in range(2,6):
     print(f"\nTable of {i}")  
     for j in range(1,11):
        print(f'{i}*{j}={i*j}')
'''
'''
colors = ['red', 'blue']
fruits = ['apple', 'banana']
for color in colors:
    for fruit in fruits:
        print(f'{color}-{fruit}')            
'''
'''
cubes = [x**3 for x in range(1, 11)]
print(cubes) 
'''
''''
text = "Hello World"
vowels = [ch for ch in text if ch.lower() in 'aeiou']
print(vowels)
'''
'''
div_by_3 = [x for x in range(1, 51) if x % 3 == 0]
print(div_by_3) 
'''
#day11:
'''
List	A list is a collection of ordered, changeable (mutable) items, enclosed in [].
Indexing	Accessing individual items using their position (starts at 0).
Slicing	Getting a part (subset) of the list using [start:end:step].
Append	Adds an element at the end of the list.
Remove	Removes the first occurrence of the specified element.
Sort	Arranges list items in ascending (default) or descending order.
'''
'''
#list creation

fruits = ['apple', 'banana', 'cherry']
print(fruits)
print(type(fruits))    
#Indexing  
print(fruits[0])   # apple
print(fruits[2])   # cherry
print(fruits[-1])
#. Slicing
numbers = [10, 20, 30, 40, 50, 60]
print(numbers[1:4])    # [20, 30, 40]
print(numbers[:3])     # [10, 20, 30]
print(numbers[3:])     # [40, 50, 60]
print(numbers[::2]) 
#Append
fruits.append('orange')
print(fruits)  
# Remove
fruits.remove('banana')
print(fruits)  

#sort
numbers = [5, 3, 8, 1]
numbers.sort()
print(numbers)  # [1, 3, 5, 8]

numbers.sort(reverse=True)
print(numbers) 
'''
#day12:tuples in python
'''
tuple	Ordered, immutable collection of items
Immutable	Cannot be changed (no append/remove)
Tuple Unpacking	Assigning tuple values directly to variables
Usage	Safer alternative to list when values shouldn't change
'''
#tuple:A tuple is a fixed, ordered collection of values.It’s defined using parentheses (), unlike lists which use [].
'''
my_tuple = (10, 20, 30)
print(my_tuple)
print(type(my_tuple)) 
'''
# Accessing Tuple Elements (Indexing)
'''
fruits = ('apple', 'banana', 'cherry')
print(fruits[0])     # apple
print(fruits[-1])  
'''
#Tuple is ImmutableYou cannot modify or add items in a tuple.
'''
fruits = ('apple', 'banana', 'cherry')
fruits[1] = 'orange'  
'''
#. Tuple UnpackingYou can assign multiple values in a tuple to variables directly:
'''
person = ('Datta', 22, 'Hyderabad')
name, age, city = person

print(name)   # Datta
print(age)    # 22
print(city) 
'''
#. Single Value Tuple
'''
x = (5)       # Not a tuple (just an int)
print(type(x))  # <class 'int'>

y = (5,)      # ✅ This is a tuple
print(type(y)) 
'''
'''
colors=('red','green','blue','pink','yellow')
print(colors)
'''
'''
colors=('red','green','blue','pink','yellow')
print(colors[0])
print(colors[4])
'''
'''
colors=('red','green','blue','pink','yellow')
colors[2]='violet'
print(colors)
'''
'''
student = ('Ravi', 18, 'Bangalore')
name,age,city=student
print(name)
print(age)
print(city)
'''
'''
numbers=(3,5,7,9,11,13,15,18)
print(len(numbers))
'''
'''
colors=('red','green','blue','pink','yellow')
if 'green' in colors:
    print('green is there in colors')
else:
    print('green is not there in colors')  
'''
'''
colors = ['red', 'blue', 'green', 'yellow'] 
colors=tuple(colors)  
print(colors)
'''
'''
t1=(3,4,5)
t2=(4,5,6)
combined=t1+t2
combined=list(combined)
combined.sort()
print(combined)
combined=tuple(combined)
print(combined)
'''
'''
numbers=(3,5,7,9,11,13,15,18)
print(max(numbers))
print(min(numbers))
'''
#day13:A dictionary is an unordered, mutable collection of key-value pairs.
'''
my_dict = {'key1': value1, 'key2': value2}
Keys are unique and must be immutable (like strings, numbers, or tuples).
Values can be of any type.
'''
# Create a Dictionary
'''
student = {'name': 'Ravi', 'age': 18, 'city': 'Bangalore'}
print(student)
'''
#Access Elements
'''
student = {'name': 'Ravi', 'age': 18, 'city': 'Bangalore'}
print(student['name'])   # Output: Ravi
print(student.get('city'))
'''
#Add/Update Elements
'''
student = {'name': 'Ravi', 'age': 18, 'city': 'Bangalore'}
student['grade'] = 'A'   # Add new key-value pair
student['age'] = 19  
print(student)
'''
# Delete Elements
'''
student = {'name': 'Ravi', 'age': 18, 'city': 'Bangalore','grade':'a'}
del student['city']      # Delete by key
student.pop('grade') 
print(student)
'''
#Loop Through Dictionary
'''
student = {'name': 'Ravi', 'age': 18, 'city': 'Bangalore','grade':'a'}
for key in student:
    print(key, student[key])

# or
for key, value in student.items():
    print(key, value)
'''
'''
car = {
    'brand': 'Toyota',
    'model': 'Fortuner',
    'year': 2022
}

print(car['brand'])       # Toyota
car['color'] = 'Black'    # Add new key
del car['year']           # Delete key
print(car)  
'''
#day14:set:A set is a collection of unique, unordered items (no duplicates allowed).
# Create a Set:Use {} or set(). Duplicates are removed.
'''
fruits = {"apple", "banana", "apple", "mango"}
print(fruits) 
'''
#Add & Remove:Use .add(), .remove(), .discard().
'''
fruits = {"apple", "banana", "apple", "mango"}
fruits.add("orange")  
fruits.remove("banana")  
fruits.discard("guava")  
print(fruits) 
'''
#. Union & Intersection& Difference
'''
a = {1,2,3,4}
b = {3,4,5,6}

print(a | b)  
print(a & b)  
print(a - b) 
'''
#. Looping:Loop through set items.
'''
fruits = {"apple", "banana", "apple", "mango"}
for fruit in fruits:
    print(fruit)
'''
#day15:Functions in Python:
# A function is a block of reusable code that performs a specific task.It helps make code organized, readable, and reusable.
#Defining and Calling a Function
'''
def greet():
    print("Hello, welcome to Python!")

greet() 
'''
#Function with Parameters:
'''
def greet(name):
    print(f'hello,{name}!')
greet('datta')    
'''
#Function with Return:
'''
def add (a,b):
    return a+b
result=add(10,5)
print('sum is:',result)  
'''
#Default Parameters:
'''
def greet(name='guest'):
    print(f'hello,{name}')
greet()
greet('datta')   
'''
#Default Parameters
'''
def greet(name,age,course='sql'):
    print(f'name:{name},age:{age},course:{course}')
greet('karun',24)
greet('datta',24,'python')  
'''
# Return Multiple Values  
''' 
def calculate(a, b):
    return a+b, a-b, a*b, a/b

sum_, diff, prod, div = calculate(10, 5)
print(sum_, diff, prod, div)
'''
#Function with *args (Variable Arguments)
'''
def add_all(*numbers):
    return sum(numbers)

print(add_all(2, 3, 5))
print(add_all(10, 20, 30, 40))
'''
#Function with **kwargs (Keyword Arguments)
'''
def student_details(**info):
    for key, value in info.items():
        print(f"{key}: {value}")

student_details(name="Datta", age=24, course="Python")
'''








