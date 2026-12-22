#sequence type
#tuple-ordered datatype,multiple datatypes allowed]
#hetrogenous
# #duplecates are allowed
# a=(10,20,30,40,"apple",12.5,1+6j,10,20)
# print(a)#(10, 20, 30, 40, 'apple', 12.5, (1+6j), 10, 20)
# print(type(a))#<class 'tuple'>

# #access using index position
# a=(10,20,30,40,"apple",12.5,1+6j,10,20)
# print(a[0])#10
# print(a[3])#40
# print(a[-1])#negative indexing-right to left #20
# #slicing
# a=(10,20,30,40,"apple",12.5,1+6j,10,20)
# print(a[1:6])#(20, 30, 40, 'apple', 12.5)
# print(a[-7:-2])#(30, 40, 'apple', 12.5, (1+6j))
# #reverse
# print(a[::-1])#(20, 10, (1+6j), 12.5, 'apple', 40, 30, 20, 10)

# #immutation
# a=(20, 10, (1+6j), 12.5, "apple", 40, 30, 20, 10)
# ##updation is not possible
# a[0]=100
# print(a)

# #insertion is not possible
# a=(20, 10, (1+6j), 12.5, "apple", 40, 30, 20, 10)
# a[9]=100
# print(a)

# #deletion not possible
# a=(20, 10, (1+6j), 12.5, 'apple', 40, 30, 20, 10)
# del a[1]
# print(a)

## to create tuple with only one item,
#you have to add a comma after the item 
#otherwise it will not recoganise it as tuple
# a=("apple",)#<class 'tuple'>
# # a=("apple")#<class 'str'>
# print(type(a))

# a=(10,20,30,40)
# print(a)
# print(type(a))
# b=list(a)
# print(b)
# print(type(b))
# b.append(100)
# print(b)
# a=tuple(b)
# print(a)
##join tuples
# a=(10,20,30,40)
# b=(100,200,3000,50000)
# print(a+b)

# ##multiply tuple-repeatation
# a=(10,20,30,40)
# print(a*3)

#count-return the no of times a specified value occure
# a=(10,20,30,40,60,40)
# print(a.count(40))

# #index return the index position
# a=(10,20,30,40,60,40)
# print(a.index(40,4))

# a=(10,20,30,40,60,40)
# print(min(a))
# print(max(a))

# #loop
# a=(10,20,30,40,60,40)
# for i in a:
#     print(i)

# a=(10,20,30,40,50,60,40)
# for i in range(len(a)):
#     print(a[i])

# #while loop
# a=(10,20,30,40,60,40)
# i=0
# while i<len(a):
#     print(a[i])
#     i+=1

# packing and unpacking
# when we create a tuple,we normally assign values to it.
# this is called packing
#a=(10,20,30,40)
#we are allowed to extract the values back into variable.
#unpacking
#the no of variables must watch the no of values in the tuple.if not
#ypu must use the asterick to collet the remaining values as the list
# fruits=("apple","mango","orange")
# (green,blue,red)=fruits
# print(green)
# print(blue)

# a=(10,20,30,40)
# (b,c,d)=a
# print(d)#too many values to unpack

# fruits=("apple","mango","orange")
# (green,blue,red,yellow)=fruits
# print(green)# not enough values to unpack
# print(blue)

# fruits=("apple","mango","orange")
# (green,yellow)=fruits
# print(green)

#asterisk
fruits=("apple","mango","orange")
(green,*yellow)=fruits
print(green)
print(yellow)

fruits=("apple","mango","orange")
(*green,*yellow)=fruits
print(green)
print(yellow)
