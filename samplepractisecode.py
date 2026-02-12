'''
name='datta'
print(name,type(name))
a = 100
b = 3.14
c = "python"
d = True
e = 3 + 4j
print(a,type(a))
print(b,type(b))
print(c,type(c))
print(d,type(d))
print(e,type(e))
x=y=z=0
print(x,y,z,type(x),type(y),type(z))
x = 50
print(type(x))
x = "50"
print(type(x))
print(bool(""))
print(bool("0"))
print(bool(0))
print(bool(None))
print(bool("datta"))
print(type(True))
print(type(False))
x = "data"
y = "data"
print(x == y)
print(x != y)
a=10
b=20
print('sum is:', a+b)
print('diff is:', a-b)
print('product is:', a*b)
print('div is:', a/b)
print('modulus is:', a%b)
print('floordiv is:', a//b)
print('expone is:', a**b)
a = 10
a += 2
a *= 3
a -= 1
print(a)
x = 10
y = 20
print(x > y)
print(x < y)
print(x == y)
print(x != y)
a = 5
b = 10
print(a > 2 and b > 5)
print(a < 2 or b < 5)
print(not a == 5)
name='datta'
age=25
print(f"hello{name},you are {age} years old")
firstname='datta'
lastname='thota'
fullname=firstname+' '+lastname
fullname=fullname.upper()
print(fullname)
fullname=fullname.title()
print(fullname)
length=len(fullname)
print(length)
marks1=int(input('enter a first subject:'))
marks2=int(input('enter a second subject:'))
marks3=int(input('enter a third subject:'))
total=marks1+marks2+marks3
average=total/3
print('total marks is:',total)
print('average marks is:',average)
radius=int(input('enter a radius:'))
area=3.14*radius*radius
print('area of circle is:',area)
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print(f"Sum  is {a + b}")
print(f"Difference is {a - b}")
print(f"Product is {a * b}")
print(f"Division is {a / b}")
'''

'''
celsius=int(input(' enter a temperature in celsius:'))
fahrenheit = celsius * 9/5 + 32
print('fahrenheit is:',fahrenheit)

fahrenheit=int(input('enter a temperature in fahrenheit:'))
celsius=(fahrenheit-32)*5/9
print('celsius is :',celsius)
print("Hi", "Datta", sep="🔥", end=" 🎉\n")
name = input("Enter your name: ")
print("Hello", name)
print("Welcome", name, sep=" >> ", end=" 😎\n")
name=input('enter a name:')
age=int(input(' enter a age:'))
city=input('enter a city name:')
print(f"{name} is {age} years old lives in {city}")
'''
'''
a=int(input(' enter a first number:'))
b=int(input('enter a second number:'))
print(f"sum is{a+b},diff is{a-b},product is{a*b},div is{a/b},floor div is{a//b},expone is{a**b}")
name=input('enter a name:')
length=len(name)
print(length)
length=int(input('enter a length value:'))
breadth=int(input('enter a breadth value:'))
area=length*breadth
print('area of rectangle is:',area)
mark1 = float(input("Enter first mark: "))
mark2 = float(input("Enter second mark: "))
mark3 = float(input("Enter third mark: "))
total = mark1 + mark2 + mark3
print(f"Total marks (as integer): {int(total)}")
'''
'''
x=input('enter a value:')
print(f'first character is {x[0]} last character is {x[-1]}')
'''
'''
x=input('enter a value:')
print(f'reverse string is {x[::-1]}')
'''
'''
x=input('enter a value:')
if x[0]==x[-1]:
    print('yes')
else:
    print('no') 
'''
'''
x=input('enter a value:')  
x=x.upper()
print(x)
x=input('enter a value:')  
x=x.lower()
print(x)
'''
'''
x=input('enter a value:')  
print(x.count('a'))
'''
'''
x = input('Enter a value: ')
print(x[1:-1])
x = input('Enter a value: ')
print(x[::2])
'''
'''
x = input('Enter a value: ')
if x.isalpha():
    print("Yes, it contains only alphabets.")
else:
    print("No, it contains other characters too.")

'''
'''
x = input("Enter a string: ")
index = x.find(' ')
print("Index of first space is:", index)
'''
'''
x = input("Enter a string: ")
index = x.find(' ')
x=x.replace(' ','-')
print(x)
print(index)
'''
'''
x=input('enter a value:')
index=x.find(' ')
position=[]
for i in range(len(x)):
     if x[i]==' ':
         position.append(i)
    
print(position) 
'''
'''
x=input('enter a value:')
vowels='aeiouAEIOU'
result=''
for char in x:
    if char not in vowels:
        
            result=result+char
        
print(result) 
'''
'''
x=input('enter a value:')
vowels='aeiouAEIOU'
result=''
for char in x:
    if char in vowels:
        
            result=result+char
        
print(result)  
'''
'''
x = input("Enter a value: ")
vowels = 'aeiouAEIOU'

result = [''.join([ch for ch in word if ch in vowels]) for word in x.split()]
print("Only vowels word-wise:", ' '.join(result))  
'''
'''
x = input('Enter a value: ')
x = x.title()
print(x)  
'''
'''
text = input('Enter a value: ')
reversetext = text[::-1]

if text == reversetext:
    print("Yes")
else:
    print("No") 
'''
'''
x=input('enter a value:')
vowels='aeiouAEIOU'
result=[]
vowelcount=0
consonantcount=0
for char in x:
    if char.isalpha():
        if char in vowels:
            result.append(char)
            vowelcount=vowelcount+1
        else:
            consonantcount=consonantcount+1
result=''.join(result)
print(result)
print(vowelcount)
print(consonantcount)   
'''
'''
x = input("Enter a value: ")
vowels = 'aeiouAEIOU'
result = []  # only characters stored
vowelcount = 0
consonantcount = 0

for char in x:
    if char.isalpha():
        result.append(char)  # just store the char
        if char in vowels:
            vowelcount += 1
        else:
            consonantcount += 1

# First, print only vowels in order from result
print(''.join([ch for ch in result if ch in vowels]))

# Then, print only consonants in order from result
print(''.join([ch for ch in result if ch not in vowels]))

# Print counts
print(vowelcount)
print(consonantcount)   
'''
'''
number = int(input("Enter a number: "))
if number < 0:
    number = -number
print("Absolute value:", number)
number = int(input("Enter a number: "))
if number % 5 == 0 and number % 11 == 0:
    print("Yes")
else:
    print("No")
x = input("Enter a letter: ").lower()
if x in "aeiou":
    print("Vowel")
else:
    print("Consonant")
a = int(input("Enter side 1: "))
b = int(input("Enter side 2: "))
c = int(input("Enter side 3: "))

if a == b == c:
    print("Equilateral triangle")
elif a == b or b == c or a == c:
    print("Isosceles triangle")
else:
    print("Scalene triangle")  
a = int(input("Enter num1: "))
b = int(input("Enter num2: "))
c = int(input("Enter num3: "))

if a <= b and a <= c:
    print("Smallest:", a)
elif b <= a and b <= c:
    print("Smallest:", b)
else:
    print("Smallest:", c)
units = int(input("Enter number of units: "))

if units <= 50:
    bill = units * 2
elif units <= 150:
    bill = (50 * 2) + ((units - 50) * 3)
elif units <= 250:
    bill = (50 * 2) + (100 * 3) + ((units - 150) * 5)
else:
    bill = (50 * 2) + (100 * 3) + (100 * 5) + ((units - 250) * 8)

print("Electricity Bill: ₹", bill)
salary = float(input("Enter your salary: "))
experience = int(input("Enter years of experience: "))

if experience > 5:
    bonus = 0.05 * salary
    total_salary = salary + bonus
    print("Total salary with bonus:", total_salary)
else:
    print("No bonus. Total salary:", salary)
weight = float(input("Enter weight (kg): "))
height = float(input("Enter height (m): "))

bmi = weight / (height ** 2)

if bmi < 18.5:
    print("Underweight")
elif 18.5 <= bmi <= 24.9:
    print("Normal")
elif 25 <= bmi <= 29.9:
    print("Overweight")
else:
    print("Obese")
age = int(input("Enter age: "))
weight = float(input("Enter weight (kg): "))

if age >= 18:
    if weight >= 50:
        print("Eligible to donate blood")
    else:
        print("Not eligible: Weight is less than 50kg")
else:
    print("Not eligible: Age must be 18 or more")
sub1 = int(input("Enter subject 1 marks: "))
sub2 = int(input("Enter subject 2 marks: "))
sub3 = int(input("Enter subject 3 marks: "))
sub4 = int(input("Enter subject 4 marks: "))
sub5 = int(input("Enter subject 5 marks: "))

total = sub1 + sub2 + sub3 + sub4 + sub5
average = total / 5

if sub1 < 35 or sub2 < 35 or sub3 < 35 or sub4 < 35 or sub5 < 35:
    print("Fail")
elif average >= 90:
    print("Grade A")
elif average >= 75:
    print("Grade B")
else:
    print("Grade C")
'''
'''
colors=['red','green','white','blue']
print(colors)
print(type(colors))
'''
'''
colors=['red','green','white','blue']
print(colors[0])
print(colors[3])
'''
'''
colors=['red','green','white','blue']
print(colors[1])
print(colors[2])
print(colors[3])
print(colors[1:4])
'''
'''
colors=['red','green','white','blue']
colors.append('orange')
print(colors)
'''
'''
colors=['red','green','white','blue']

colors.pop()
print(colors)
'''
'''
nums = [12, 5, 8, 19, 3]
nums.sort()
print(nums)
'''
'''
nums = [12, 5, 8, 19, 3]
nums.sort(reverse=False)
print(nums)
'''
'''
even=list(range(2,21,2))
print(even)
'''
'''
nums = [12, 5, 8, 19, 3]
print(len(nums))
'''
'''
values=[]
for i in range(5):
    val=input(f'enter value{i+1}')
    values.append(val)
print(values)
'''
'''
numbers=[]
for i in range(5):
    num=input(f'enter value{i+1}')
    numbers.append(num)
    print(numbers)
print('largest num is:',max(numbers))
print('smallest num is:',min(numbers))
'''
'''
names=['datta','karun','yogi','bala']
print(names[::-1])
'''
'''
l1=[4,5,6]
l2=[3,4,5]
combined=l1+l2
combined.sort()
print('combined list is:',combined)
'''
'''
num=[1,3,5,7,2,4,9,6]
total=sum(num)
print(total)
'''
'''
fruits=['mango','banana','apple','guava']
fruits[1]='grape'
print(fruits)
'''
'''
num=[1,3,5,3,7,8,9,0]
num.pop()
print(num)
'''
'''
fruits=['mango','banana','apple','guava']
reversed_fruits=fruits[::-1]
print(reversed_fruits)
'''
'''
num=[1,3,5,3,7,8,9,0]
num.sort(reverse=True)
print(num)
'''
'''
fruits=['mango','banana','apple','guava']
print(fruits.count('apple'))
'''
'''
num=[1,2,3,1,5,7,2,8,4,9,11,3,7,9]
remove=[]
for i in num:
    if i not in remove:
        remove.append(i)
print(remove)
'''
'''
list1=[1,2,3]
list2=[4,5,6]
mergedlist=list1+list2
print(mergedlist)
'''
'''
list1=[1,2,3]
list2=[4,5,6]
print(list1.extend(list2))
print(list1)
'''
'''
num=[1,2,3,1,5,7,2,8,4,9,11,3,7,9]
print(min(num))
print(max(num))
'''
'''
num=[1,3,5,2,7,4,9,11,6,8,20,21,14,13,19]
for i in num:
    if i  % 2 == 0:
        print(i)
'''
'''
fruits=('mango','banana','apple','guava')
print(fruits[0])
print(fruits[-1])
'''
'''
fruits=('mango','banana','apple','guava')
if 'banana' in fruits:
    print('it exists')
else:
    print('not exists') 
'''
'''
fruits=('mango','banana','apple','guava')
print(len(fruits))
'''
'''
fruits=('mango','banana','apple','guava')
print(fruits.count('apple'))
'''
'''
fruits=('mango','banana','apple','guava')
fruits=list(fruits)
fruits[1]='watermelon'
fruits=tuple(fruits)
print(fruits)
'''
'''
tuple1=(1,2,3,)
tuple2=(3,4,5)
concetanate=tuple1+tuple2
print(concetanate)
'''
'''
fruits=('mango','banana','apple','guava')
indexofmango=fruits.index('mango')
print(indexofmango)
'''
'''
fruits=('mango','banana','apple','guava')
a,b,c,d=fruits
print(a)
print(b)
print(c)
print(d)
'''
'''
tuple=(1,2,(10,20,30),4)
print(tuple[2],tuple[1])
'''
'''
tuple1=(1,3,5,7)
tuple2=(2,3,6,7)
for item in tuple1:
    if item in tuple2:
        print(item)
'''

#Function: Sum, Difference, Product, Quotient
'''
def calculate(a, b):
    return a+b, a-b, a*b, a/b

s, d, p, q = calculate(10, 5)
print("Sum:", s, "Diff:", d, "Prod:", p, "Quotient:", q)
'''

#Function: Even or Odd
'''
def even_odd(num):
    if num %2==0:
        print('even')

    else:
        print('odd')
even_odd(6)      
'''
#Function: Factorial
'''
def Factorial(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    return fact
print(Factorial(5))  
'''
#Function: Reverse String
'''
def reverse_string(s):
    return s[::-1]
print(reverse_string('datta'))   
'''
# Function: Prime Check
''''
def is_prime(n):
    if n<=1:
        return False
    for i in range(2,int(n**0.5)+1) :
        if n%i==0:
            return False   
    return True            
print(is_prime(7))
print(is_prime(12))
print(is_prime(1))
print(is_prime(0))
print(is_prime(-1))
'''
#Function: Default Parameter
'''
def greet(name=""):
    if name == "":
        print("Good Morning")
    else:
        print(f"Good Morning, {name}")

greet()
greet("Datta")

def greet(name="datta"):
    if name == "":
        print("Good Morning")
    else:
        print(f"Good Morning, {name}")
greet()
greet("ntr")
'''
#Function: Largest Among 3 Numbers
'''
def largest(a,b,c):
    return max(a,b,c)
print(largest(15,18,7))   
'''
#Function: Sum of Even Numbers in List
'''
def sum_even(num):
    total=0
    for n in num:
        if n %2==0:
            total+=n
    return total        
print(sum_even([1,2,3,4,5]))  
'''
#Function: Palindrome Check
'''
def is_palindrome(word):
    return word == word[::-1]

print(is_palindrome("madam"))  
print(is_palindrome("python"))  
'''
#Function: Count Vowels
'''
def count_vowels(s):
    vowels = "aeiouAEIOU"
    count = 0
    for ch in s:
        if ch in vowels:
            count += 1
    return count

print(count_vowels("Hello World"))
'''



     
                   
    
 











