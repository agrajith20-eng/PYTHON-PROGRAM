# def hello():
#     print("welcome to python functions")
#     print("userdefined function")

# hello()
# hello()
# print("ho")
# print("ok")
# hello()

# def add(a,b):
#     print(a+b)

# add(10,20)
# add(100,200)

# x=int(input("enter the number::"))
# y=int(input("enter the number::"))
# def add(a,b):
#     print(a+b)
# add(x,y)
"""#arguments-informations can be passed into functions an argument
#you can add as many arguments as you want,just seperate them, with comma
#a parameter-is the variable listed inside the parenthesis in the function definition
"""
# x=int(input("enter the number:"))
# def mod(x):
#     print()
# if x%2==0:
#     print("the number is even")
# else:
#     print("the number is odd")
# mod(x)

"""no of parameters
by defalt a function must be called with the correct no of arguments
if your function expects 2 arguments you must callit with exactly 2 arguments"""

"""1,   default arguments-you can assign defalt values to parameters,
if the function is called without an argument it uses the default values"""

# def display(name,age=20):
#     print(f"name is {name} and age is{age})")

# display("ammu",25)
# display("ajay",30)
# display("agrajith")
# display("amal")

""" keyword argument-you can send aRGUMENTS WITH THE key values syntax way with keyword argument
   the order of the argument doesnot matter"""
# def students(a,b,c):
#     print(a)
#     print(b)
#     print(c)

# students(a="annu",b="janu",c="agra")

# def student(name,age,course):
#     print(f"name is {name} and age is {age} course is {course})")
# student(age=10,course="maths",name="aggu")

# positional argument
# def display(animal,name):
#     print("i have a",animal)
#     print(f"my{animal}'s name is {name}")

# display("dog","buddy")

"""mixing positional and keyword arguments
you can mix positional and keyword argument in a function call
positional arguments must come before keyword arguments"""


# def display(animal,name,age):
#     print("i have a",age,"year old",animal,"named",name)

# display("dog",age=2,name="buddy")

"""#positional only arguments
you can specify that a function have only positional arguments
to specify positional only arguments add,/after the arguments"""
    
# def display(name,age,/):
#     print(name,age)

# display("ammu")

"""keyword only arguments
to specify that a function can have only keyword arguments add*, before
the arguments
"""
# def display(*,name):
#    print(name)

# display(name="ammu")

# def display(*,name,age):
#    print(name,age)

# display(name="ammu",age=10)

"""combining positional only and keyword only arguments
# you can combine both arguments types in the same function
"""
# def display(a,b,/,*,c,d):
#     print(a,b,c,d)
# display(10,20,d=100,c=200)

'''*args arbitary arguments
if you do not know how many arguments will be passed into your function
add*before the parameter name.this way the function will recive a tuple 
of argumewnts and can access the items according'''
# def display(*,name):
#    print(name)

# display("name","akhil","ajay")
# display("hari","bobin")

"""sum of any no:ofarguments"""

# def display(*num):
#     total=0
#     for i in num:
#         total=total+i
#     print(total)

# display(10,20,30)

"""if you donot know how many keyword arguments will be passed into your
function add two asterisk** before the parameter name"""
# def display(**name):
#     print(name)
    
# display(a=10,b=20,c=30)
# display(w=101,x=201,y=301,z=100)


"""#pass-statement is null statement,it is ued as place holder when a statement is sythactically tre
requied but you don't want to exicute any code yet"""
def display():
    pass
display()

"""doc string in python is string used to discribe the purpose and
fun of a module class or fun it explain what the course does make 
it easier for developers to understand and maintain the prgm"""

def display():
    """this is just a function"""
    print("hello")
display()

#access docstring

print(display.__doc__)

"""#return
the return statement in python is used to send a result or 
value back from a fun to the  place where the fun was called
it also terminate the exicution of the fun"""

# def sum(a,b):
#     print(a-b)

#     return a+b
# print(sum(10,30))

# def sum(a,b):
   

#     return a+b
# c=sum(10,30)
# print(c)

def display(a,b):
    sum=a+b
    sub=a-b
    return sum,sub
c=display(10,60)
print(c)

# scope
# local scope A VARIABLE DICLARED INSIDE A FUNCTION IS CALLED ALOCAL VARIABLE
"""IT CAN BE ACCESSED ONLY WITH IN THAT FUNCTION"""
def show():
    x=10
    print("inside",x)
    show()
print("outside",x)

"""scope ref to the region  of aprgm where a veraible can be accssed or 
used i python there are for main types of scopes
    they are known as LEGB"""