'''print('hello world')
# variable practising examples
x = 5
print(x)
print(type(x))

z = 10
print(z)
print(type(z))

c = 3
print(c)
print(type(c))

f = 3.14
print(f)
print(type(f))

e = 1000
print(e)
print(type(e))

# String variables
name = 'datta'
print(name)
print(type(name))

language = 'Python'
print(language)
print(type(language))

city = 'Hyderabad'
print(city)
print(type(city))

country = 'India'
print(country)
print(type(country))

greeting = 'Hello'
print(greeting)
print(type(greeting))

status = 'Active'
print(status)
print(type(status))

email = 'test@example.com'
print(email)
print(type(email))

phone = 1234567890
print(phone)
print(type(phone))

# Boolean variables
is_logged_in = True
print(is_logged_in)
print(type(is_logged_in))

has_access = False
print(has_access)
print(type(has_access))

is_admin = True
print(is_admin)
print(type(is_admin))

is_student = False
print(is_student)
print(type(is_student))

is_active = True
print(is_active)
print(type(is_active))

# List variables
fruits = ["apple", "banana", "cherry"]
print(fruits)
print(type(fruits))

scores = [90, 85, 88]
print(scores)
print(type(scores))

languages = ["Python", "Java", "C++"]
print(languages)
print(type(languages))

marks = [45, 78, 92, 60]
print(marks)
print(type(marks))

empty_list = []
print(empty_list)
print(type(empty_list))

# Dictionary variables
student = {"name": "Ravi", "age": 21}
print(student)
print(type(student))

employee = {"id": 101, "dept": "HR"}
print(employee)
print(type(employee))

book = {"title": "Python 101", "author": "Guido"}
print(book)
print(type(book))

car = {"brand": "Toyota", "model": "Corolla"}
print(car)
print(type(car))

empty_dict = {}
print(empty_dict)
print(type(empty_dict))

# Arithmetic examples
x = 5 + 3
print(x)
print(type(x))

y = 10 * 2
print(y)
print(type(y))

z = 100 / 4
print(z)
print(type(z))  # Note: Division always returns float

area = 3.14 * 5 * 5
print(area)
print(type(area))

sum_of_two = 10 + 15
print(sum_of_two)
print(type(sum_of_two))

# Input variables (these will take input as string)
name = input("Enter your name: ")
print(type(name))

age = input("Enter your age: ")
print(type(age))  # Still string unless converted to int

city = input("Enter your city: ")
print(type(city))

email = input("Enter your email: ")
print(type(email))

hobby = input("Enter your hobby: ")
print(type(hobby))

# Miscellaneous variables
pi = 3.14159
print(pi)
print(type(pi))

username = "datta"
print(username)
print(type(username))

password = "secret123"
print(password)
print(type(password))

is_verified = True
print(is_verified)
print(type(is_verified))

course = "Data Science"
print(course)
print(type(course))'''

#data types
# 1.list square brackets[]
#List items are ordered, changeable, and allow duplicate values.
'''Ordered: Items have a fixed position (index).
 Changeable: You can update items (fruits[1] = 'grape').
Duplicates allowed: 'apple' appears twice.'''
'''
fruits=['apple','banana','cherry','apple']
print(fruits)
print(type(fruits))
#ordered : output comes same as input while we add new elements to the list that will added in the last in the list
#o/p:['apple','banana','cherry','apple']
#indexed:Indexed means each item in a list has a position number, starting from 0.
#o/p:fruits(0)='apple',fruits(1)='banana',fruits(2)='cherry',fruits(3)='apple'
#changable:list items cam be changable for example fruits(1)='banana' ia actual we change into fruits(1)='guava' is changed
print(fruits[2])
print(fruits[3])
fruits[3]='guava'
print(fruits)
fruits.append('watermelon')
print(fruits)
'''
''''
numbers=[0,1,5,7,4,19,10]
print(numbers)
print(type(numbers))
'''
'''
language=['python','java','c','nodejs']
print(language)
print(type(language))
'''
'''
num1=list(range(10))
print(num1)
print(type(num1))
'''
'''
num2=list(range(1,20))
print(num2)
print(type(num2))

even=list(range(0,20,2))
print(even)
print(type(even))

odd=list(range(1,20,2))
print(odd)
print(type(odd))

reverse=list(range(10,0,-1))
print(reverse)
print(type(reverse))
'''
'''
name=list('datta')
print(name)
print(type(name))

word=list('hello world')
print(word)
print(type(word))

vowels=list('aeiou')
print(vowels)
print(type(vowels))

alphabets=list('abcdefg')
print(alphabets)
print(type(alphabets))

chars=list('123abc')
print(chars)
print(type(chars))
'''
'''
zeros=[0]*5
print(zeros)
print(type(zeros))

true=[True]*3
print(true)
print(type(true))

char=['a']*2
print(char)
print(type(char))

one=[1]*8
print(one)
print(type(one))

mix=[0,'v',False]*4
print(mix)
print(type(mix))
'''
'''
matrix = [[1, 2], [3, 4], [5, 6]]
print(matrix)
print(type(matrix))

names = [['Ram', 'Sita'], ['ravan', 'Mandodhari']]
print(names)
print(type(names))


grid = [[0]*3, [1]*3, [2]*3]
print(grid)
print(type(grid))


table = [[i*j for j in range(3)] for i in range(3)]
print(table)
print(type(table))

bool_grid = [[True, False], [False, True]]
print(bool_grid)
print(type(bool_grid))
'''
'''
x = list((1, 2, 3))
print(x)
print(type(x))

y = list(set([1, 2, 2, 3]))
print(y)
print(type(y))


z = list({'a': 1, 'b': 2})
print(z)
print(type(z))

w = list(enumerate(['a', 'b', 'c']))
print(w)
print(type(w))

t = list(map(str, range(5)))
print(t)
print(type(t))
'''
'''
directors=['raj mouli','sandeep reddy vanga','prasanth neel','nag ashwin']
print(directors) #prints all lists elements
print(directors[3]) # prints index of 3 'nag ashwin'
directors.append('sukumar') # new element added to the list 'sukumar'
print(directors)
directors.sort() # all elements will be arranged in ascending order
print(directors)
directors[3]=('vetrimaran')# 'vetrimaran' is added to the index of 3
print(directors)
directors.append('raj mouli') # duplicate element means 'raj mouli' is added to the list
print(directors)
directors.sort() 
print(directors)
'''
'''
hero=['bob','ntr','prabhas','ram charan','allu arjun']
print(hero) # it prints all list elements
print(hero[0])# it prints index of 0 'bob'
hero.append('datta') # it is added new element into the list 'datta'
hero.append('bob') # it is adding duplicate element in list 'bob' already there again new element is adding
hero[5]=('pavan kalyan')
print(hero)
hero.sort()
print(hero)
hero.remove('bob')
print(hero)
'''
'''
heroines=['mrunal thakur','sai pallavi','anushka shetty','pooja hegde']
print(heroines[2]) # prints index of 2 'anushka shetty
heroines.append('rashmika mandhanna') # it is adding new element to tjhe list 'rashmika mandhanna'
heroines.append('mrunal thakur') # it is adding duplicate element to ths list 'mrunal thakur'
heroines[2]=('sweety') # it prints sweety in the index of 2 means 'anushka shetty' replaced as 'sweety'
print(heroines)
heroines.sort() # it prints all lists in ascending order
heroines.remove('mrunal thakur') # it removes 'mrunal thakur' in list there is 2 mrunal thakur in list one mrunal thakur will be deleted
print(heroines)
''' 
'''
producers=['allu arvind','dil raju','mythri','vamsi','nani']
print(producers[3]) # it prints index of 3 'vamsi'
producers.append('dvv') # it is adding 'dvv' in the list
producers[2]=('naveen') # it prints 'mythri' is replaced by 'naveen'
producers.append('nani') # it prints 'nani' duplicate element will be added in list
producers.sort()
print(producers)
producers.remove('nani')
print(producers)
'''
'''
music_directors=['anirudh','sai abhayankar','thaman','yuvan shankar raja','ar rehman']
music_directors.append('ilaya raja') # it prints 'ilaya raja' is adding to the list
print(music_directors[4]) # it prints index of 4 'ar rehman'
music_directors.append('thaman') # it prints 'thamn' is adding to the list means duplicate element is adding
music_directors[0]=('anirudh ravichandran')# it prints 'anirudh ravichandran' is added to the list by replace of 'anirudh' means that 'anirudh' is replaced by 'anirudh ravichandran'
music_directors.sort()
music_directors.remove('thaman')
print(music_directors)
'''
'''
comedian=['brahmanandam','satya','vennala kishore','saptagiri','priya darshi']
comedian.append('rahul ramakrishna') 
print(comedian[0])
comedian.sort()
print(comedian)
comedian.append('brahmi')
comedian[0]=('brahmi')
print(comedian)
'''




# 2. tuple paranthesis()
#Tuple items are ordered, unchangeable, and allow duplicate values.
'''
vehicles=('car','bike','lorry','bus')
print(vehicles)
print(type(vehicles))
#vehicles(2)='auto error unmutable cannot changable
#ordered: output  came same as input that is ordered 
#unchangable: in tuple we cannot add element remove element eg vehicles.append('cycle'),vehicles() vehicles(3)='auto'
print(vehicles[2])
#print(vehicles(2)) error because using peranthesis square brackets is right
'''
name='datta'
print(name,type(name))


