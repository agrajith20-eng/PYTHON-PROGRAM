# def show():
#     x=10#local variable
#     print("inside",x)
# show()
# print("outside",x)#not possible    

# #local scope 
# def show():
#     x=10
#     print("inside",x)
# show()
# print("outside",x)#not possible

# #enclosind scope-when a function is defined inside another function the inner function can access variable from the outer function


# def outer_function():
#     x=50
#     def inner_function():
#         print(x)
#     inner_function()

# outer_function()

# #global scope- a variable declared outside all function is called  global variable
# x=100
# def display():
#     print("inside",x)
# display()
# print("outside",x)

#global keyword - if you want to modify a variable inside a function use the global keyword
# x=100#global variable
# def display():
#     global x #x=100
#     x=x+1
#     print("inside",x)
# display()    
# print("outside",x)

#built in scope- python has predefined names and functions that are available everywhere
#print("hello")
#print(len("hello"))

#LEGB RULE
#Python searches for a variable in the following order
#L_LOCAL-inside the current function
#E_ENCLOSING-inside the current function
#G_GLOBAL-outside all functios
#B-built_in-python's predefined names

#RECURSION- A programming technique in which a function calls itself repeatedly to solve problem (inteview qstns)
#it will coninue until python raises RecursionError
# def display():
#     print("hello") 
#     display()
# display()

#recursion with stopping condition

# def count(n):# n=5 n=4 ....... n=0
#     if n==0: #5==0 4==0 ........0==0 
#         return
#     print(n)
#     count(n-1)#count(4) count(3) ......count(0)
# count(5)    

#factorial of a number using recursion


#lambda functions- it is a small anonymous function in python that is defined using the lambda keyword. it deoes'nt have a name and
# it is generally used for short and simple operations
#*****important*****:-it can take any no of arguments but it can only have one expression **interview qstn**
#multiple arguments
#syntax 
# #lambda argument:Expression
# # x=lambda a,b:a+b
# # print(x(100,20))
# # #syntax 
# # #lambda argument:Expression
# # #square of a number
# # x=lambda a:a*a #or a**2
# # print(x(100))

# #find the biggest among 2 numbers
# # # x=lambda a,b:a if a>b else b
# # # print(x(100,20))


# # #even or odd
# # x=lambda a:"even" if a%2==0 else "odd"
# # print(x(2))
# # print(x(5))

# # #or by giving input from user 

# # x=int(input("enter an no:"))
# # y=lambda a:"even" if a%2==0 else "odd"
# # print(y(x))

# #filter()-it creates a list of items for which a function returns true
# x=[1,2,3,4,5,6,7,8,9,10]
# eve_num=list(filter(lambda a:a%2==0,x))
# print(eve_num)
# #or
# eve_num=list(filter(lambda a:a%2==0,range(1,101)))
# print(eve_num)

# #Map()-function applies a function or operation to every items in a iterable
# x=[1,2,3,4,5,6,7,8,9,10]
# square_num=list(map(lambda a:a**2,x))
# print(square_num)

# #Reduce()- to perform an operation on all elements off a list and reduce them to a single value
# from functools import reduce
# x=[1,2,3,4,5]#1+2+3+4+5
# y=reduce(lambda a,b:a+b,x)#1,2 a=3 b=3 a=6 b=4 a=10 b=5 15
# print(y)

#sorted()-to sort elements based on a custom condition
# # sorted(iterable,key=lambda x:len(x))

# names=["anu","akhil","bijin"]
# result=sorted(names,key=lambda x:len(x))
# print(result)

"""# #Lamda functions questions"""
# #Basic level
# #1.lamda function to add two numbers
x=lambda a,b:a+b
print(x(100,20))


# #2.substract 2 numbers
# x=lambda a,b: a-b
# print(x(100,20))
#3multiply 2 numbers
# x=lambda a,b: a*b
# print(x(100,5))
# #4divide 2 numbers
# x=lambda a,b: a/b
# print(x(6,3))
# #5square of 2 numbers
# x=lambda a:a*a
# print(x(3))
#6cube of a numbers
# x=lambda a:a**3
# print(x(2))
#7find biggest of two numbers
# x=lambda a,b:a if a>b else b
# print(x(5,3))
#8smallest of 2 numbers
# x=lambda a,b: a if a<b else b
# print(x(12,5))
#9.even or odd
# x= lambda a: "even" if a%2==0 else "odd"
# print(x(2))
# print(x(3))
#10positive negative or zero
# y=int(input("enter a number"))
# x= lambda a:"positive number" if a>0 else("negative" if a<0 else "zero")
# print(x(y))
# 
# intermediate level -map() questions
# 11 use lambda and map to find the square of every number in a list
  
# x=[1,2,3,4,5,6,7,8,9,10]
# square_num=list(map(lambda a:a**2,x))
# print(square_num)

# #12.use lambda and map to multiply every element by 5 in a list
# x=[1,2,3,4,7,0,5]
# mul_5=list(map(lambda b:b*5,x))
# print(mul_5)
# #13.lambda and map() to add 10 to every number in a list
# x=[1,2,3,4,5]
# add_10=list(map(lambda z:z+10,x))
# print(add_10)
#14. lambda and map to convert all names to uppercase
# word_list=["amma","azs","waq"]
# upper_case_list=list(map(lambda x:x.upper(),word_list))
# print(upper_case_list)
# # #15 lambda and map to find length of each word in a list
# x=["aaa","uyu","awqws"]
# y=list(map(lambda z:len(z),x))
# print(y)
#
#intermediate level - filter()
##16.use lambda and filter to find even numbers from a list
# x=[1,2,3,4,5,6,7,8,9,10]
# eve_num=list(filter(lambda a:a%2==0,x))
# print(eve_num)
# #or
# eve_num=list(filter(lambda a:a%2==0,range(1,101)))
# print(eve_num)

#17.use lambda and filter to find odd
# x=[1,2,3,4,5,6]
# odd=list(filter(lambda a:a%2!=0,x))
# print(odd)
#18.use lambda and filter to find number greater than 50
# nums=[1,2,33,444,55,50,51,0]
# great_50=list(filter(lambda z:z>50,nums))
# print(great_50)
# #19.lambda and filter to find number divisible by 5
# n=[10,5,3,7,55]
# divis_by_5=list(filter(lambda n:n%5==0,n))
# print(divis_by_5)
# #20. to  find positive number from a list
# num=[1,3,-33,9,-77]
# pos=list(filter(lambda num:num>0,num))
# print(pos)




# 21. Use lambda and filter() to find words starting with the letter 'A'.


# words = ["Apple", "Banana", "Ant", "Cat", "Avocado", "Dog"]

# result = list(filter(lambda a: a.startswith("A"), words))

# print(result)




# # 22. Use lambda and filter() to remove empty strings from a list.


# words = ["Python", "", "Java", "", "Django", ""]

# result = list(filter(lambda a: a != "", words))

# print(result)


# # Advanced Level – sorted()

# # 23. Use lambda and sorted() to sort numbers in ascending order.


# numbers = [50, 20, 80, 10, 40, 30]

# result = sorted(numbers, key=lambda a: a)

# print(result)


# # 24. Use lambda and sorted() to sort numbers in descending order.

# numbers = [50, 20, 80, 10, 40, 30]

# result = sorted(numbers, key=lambda a: a, reverse=True)

# print(result)



# # 25. Use lambda and sorted() to sort names based on their length.

# names = ["Karthik", "Ammu", "Rahul", "Alexander", "John"]

# result = sorted(names, key=lambda a: len(a))

# print(result)




# # 26. Use lambda and sorted() to sort students based on their marks.


# students = [
#     ("Ammu", 85),
#     ("Rahul", 70),
#     ("Karthik", 95),
#     ("John", 60)
# ]

# result = sorted(students, key=lambda a: a[1])

# print(result)


# # Advanced Level – reduce()

# # Import reduce before using it.

# from functools import reduce

# # 27. Use lambda and reduce() to find the sum of all numbers in a list.

# from functools import reduce

# numbers = [10, 20, 30, 40, 50]

# result = reduce(lambda a, b: a + b, numbers)





# # 28. Use lambda and reduce() to find the product of all numbers.

# from functools import reduce

# numbers = [2, 3, 4, 5]

# result = reduce(lambda a, b: a * b, numbers)

# print(result)






# # 29. Use lambda and reduce() to find the largest number in a list.

# from functools import reduce

# numbers = [10, 50, 20, 80, 30, 60]

# result = reduce(lambda a, b: a if a > b else b, numbers)




# # 30. Use lambda and reduce() to find the smallest number in a list.

# from functools import reduce

# numbers = [10, 50, 20, 80, 30, 60]

# result = reduce(lambda a, b: a if a < b else b, numbers)

# print(result)


students=[("arun",85),("anu",45),("rahul",73),("ajay",67)]
result=sorted(students,key=lambda x:x[2])
print(result)