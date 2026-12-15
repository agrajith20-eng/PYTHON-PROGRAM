#string-sequence of characters enclosed in single or double quotes
# a="hello"
# print(a)
# print(type(a))

# #multiline string stored in triple quotes
# a='''hello hai'''
# print(a)
# print(type(a))

# a="hello world"
# print(a)
# # indexing-accessing individual characters
# # of the string using Index 
# # left to right indexing-starts from 0
# print(a[0])
# print(a[5])
# print(a[6])
# print(a[8])
# # right to left indexing-starts from -1
# print(a[-1])
# print(a[-2])

#slicing-accessing a range of characters from a string using index
# a="hello python programming"
# print(a[start:end-1])
# print(a[1:4])
# print(a[1:])#starts with 1 and rest of the string
# print(a[:4])#start with 0
# print(a[:])#complete string
# print(a[1:10:2])#el yh

# #negative slicing
# print(a[-5:-1])#mmin

#reverse string
# print(a[::-1]) 

# a="helllo"
# for i in a:#i=h  i=e i=l
#     print(i)#h e

# # immutable dara-type-strings are immutable data type which means
# # we cannot change the value of the string once it is created
# # updation not possible
# a="hello"
# a[0]="m"
# print(a)
# # insertion not possible
# a="hello"
# a[5]="m"
# print(a)

# # delete string
# a="hello"
# del a[1]
# print(a)

# #f-string
# name="agrajith"
# age=24
# print("my name is",name,"and my age is",age)
# #print("my name is"+name,"and my age is",age)
# print(f"my name is {name} and my age is {age}")
# print(f"addition is {10+5}")

# #methods
# #capitalize converts first chara to uppercase
# a="welcome to python"
# b=a.capitalize()
# print(b)
# #count() returns the number of times a spesific value occurs in the string
# a="welcome to python"
# print(a.count("python"))#1
# print(a.count("t"))#2
# #upper
# a="welcome to python"
# print(a.upper())#WELCOME TO PYTHON
# #lower
# a="welcome to python"
# print(a.lower())#welcome to python
# #isupper
# a="welcome to python"
# print(a.isupper())#False

# a="welcome to python"
# print(a.islower())#True

# a="welcome to python"
# print(a.title())#Welcome To Python

# a="welcome to python"
# print(a.istitle())#False

# #isalpha
# a="welcome to python1232354"
# print(a.isalpha())


# #islanum
# a="welcome to $python1232354"
# print(a.isalnum())

# a="1231212"
# print(a.isdigit())

# a="1231212"
# print(a.isnumeric())

# a="1231212"
# print(a.isdecimal())

#find()
# a="welcome tow pythwon"
# print(a.find("w"))
# print(a.find("w",2))
# print(a.find("w",12,17))
# print(a.find("z"))


# #index()-returns the index position otherwise error
# a="welcome to python"
# print(a.index("python"))
# print(a.index("w"))
# print(a.index("z"))

# #len()
# a="hello world"
# print(len(a))

# #strip()
# a="   hello world  "
# print(len(a))
# print(a)
# b=a.strip()
# print(b)
# print(len(b))

# #lstrip
# a="   hello world  "
# print(len(a))
# print(a)
# b=a.lstrip()
# print(b)
# print(len(b))

# #rstrip
# a="   hello world  "
# print(len(a))
# print(a)
# b=a.rstrip()
# print(b)
# print(len(b))

# #swapcase()
# a="WELCOME to python"
# b=a.swapcase()
# print(b)

# #zfill()-add zeros to the begining of the string
# a="500"
# b=a.zfill(20)
# print(b)


# #isspace()
# a=" "
# print(a.isspace())

# a="welcome to python"
# print(a.index("t"))
# print(a.rindex("t"))

# #replace()
# a="welcome to python"
# print(a.replace("python","java"))
# print(a.replace("t","c",2))

# #startswith()
# a="welcome to python"
# print(a.startswith("w"))
# print(a.startswith("t"))

# #endswith()
# a="welcome to python"
# print(a.endswith("n"))

# #split()
# a="welcome#to#python#hello"
# print(a.split("#"))
# print(a.split("#",2))
# print(a.rsplit("#",2))

#ljust
# a="welcome"
# print(a.ljust(10,"*"))
# print(a.rjust(10,"*"))
'''to insert acharacter that aere ilegale in string using escape character an escape char 
is a backslash followed by the chara you want to insert'''

# a="we are the so-called\'vikings\' from the north "
# print(a)#we are the so-called'vikings' from the north

# a="we are the so-called vikings\nfrom the north "
# print(a)#we are the so-called vikings
# #from the north 

# a="we are the so-called vikings\tfrom the north "
# print(a)#we are the so-called vikings    from the north

# a="we are the so-called vikings\bfrom the north "
# print(a)#we are the so-called vikingfrom the north 

# a="welcome"
# for i in a:
#     print(i)

# #range()
# a="welcome"
# for i in range(len(a)): #range(7) 0,1,2,....6
#    print(a[i])

# a="welcome"
# i=0

# while i<len(a):
#     print(a[i])
#     i+=1

a="hello"
b="world"
print(a+""+b)
