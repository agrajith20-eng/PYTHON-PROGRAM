"""a=int(input("enter the first number:"))
b=int(input("enter the second number:"))
c=a+b#addition
d=a-b#sub
f=a*b#mul
g=a/b#div
h=a%b#mod
j=a//b#floor div
n=a**b
print(c)
print(d)
print(f)
print(g)
print(h)
print(j)
print(n)"""



"""a=int(input("enter the first number:"))
b=int(input("enter the second number:"))
c=a//b
print(c)
print(type(c))"""

"""a=int(input("enter the first number:"))
print(a**3)"""

# assigment operators+=,-=,/=,*=,**=,//=,%=
# a=10
# a+=20
# a-=10
# a/=2
# a*=5
# a**=3
# a%=3
# print(a)

#comparison operators(==,!=,<,>,<=,>=)
#==
# a=10
# b=10
# print(a==b)#(equal==)
# print(a!=b)#(not equal!=)

# #<
# a=10
# b=20
# print(a<b)
# print(a>b)
# print(a<=b)
# print(a>=b)

#and
# a=10
# b=20
# print(a>0 and b==20)
# print(a<0 and b==20)
# print(a<0 and b>25)

# # or
# a=10
# b=20
# print(a>0 or b==20)
# print(a<0 or b==20)
# print(a<0 or b>25)

# #not
# a=10
# b=20
# print(not(a>0 and b==20))

#membership operator

# a="apple"
# print("p" in a)

# #in
# a="python is a programming language"
# print("python" in a)
# print("java" in a)

# #not in 
# a="python is a programming language"
# print("python" not in a)
# print("java"not in a)


'''==checks whether two values are equal is checks whether 
two variable reffers to the same object in memmory'''
#identity operators
#is 
# a=10
# b=20
# print(a is b)
# print (id(a))
# print(id(b))

# #list

# a=[10,20,30]
# b=[10,20,30]
# print(a is b)
# print (id(a))
# print(id(b))

# #is 
# a=10
# b=a
# print(a is b)
# print (id(a))
# print(id(b))

# #is not
# a=[10,20,30]
# b=[10,20,30]
# print(a is not b)

#if statement



# a=int(input("enter a no:"))
# if a>0:
#     print(a,"is positive")
# elif a==0:
#     print(a,"is zero")
# else:
#     print(a,"is negative")

# a=int(input("enter a no:"))
# if a>0:
#     if a==20:
#         print(a,"is positive and equal to 20")
#     else:
#          print(a,"is positive and not equal to 20")
# else:
#      print(a,"is negative")


#shorthand if
# num=int(input("enter the number:"))
# result="even" if num%2==0 else"odd"
# print(result)             
              
# num=int(input("enter the number:"))
# result="positive" if num>0 else "negative" if num<0 else "zero"
# print(result)
              
# i=1
# while i<=5:
#     print("hello")
#     i+=1
         
# i=1
# while i<=10:
#     print(i)
#     i+=1

# i=1
# sum=0
# while i<=5:
#     sum=sum+i 
#     print(sum)  
#     i+=1
   

# num=int(input("enter the number"))
# i=1
# while i<=20:
#     print(i,"*",num,"=",i*num)  
#     i+=1 
    
# num=int(input("enter the number"))
# i=1
# while i<=20:
#     print(i,"+",num,"=",i+num)  
#     i+=1
    
   
# num=int(input("enter the number"))
# i=1
# while i<=5:
#     print(i,"-",num,"=",i-num)  
#     i+=1
             
#else   
# i=1
# while i<=10:
#     print(i)
#     i+=1
# else:
#     print("finished")    

# i=1
# while i<=5:
#     if i==3:
#         break
#     #print(i)
#     i+=1
# print(i)

    
# i=0
# while i<=5:
#     i+=1
#     if i==3:
#         continue
#     print(i)

    
# num=int(input("enter the number"))
# i=1
# while i<=10:
#    result=num*i
#    if result>50:
#        break
#    print(i,"*",num,"=",result)
#    i+=1
   

# 
# while 1:
#     num=int(input("enter the number:"))

#     if num==0:
#          break
#     print(num)


     
# count=0     
# while 1:
#     num=int(input("enter the number:"))
#     if num==0:
#          break
#     count+=1

# print(count)

# while 1:
#      num=int(input("enter the number:")) 
#      if num<0:
#           break
#      print(num)


'''Print numbers from 1 to 20, but skip all even numbers.'''
# 
#     i+=1
#     if i%2==0:
#          continue
#     print(i)
        
'''⁠Print numbers from 1 to 20, but skip all odd numbers.'''  
# i=0   
# while i<20:
#     i+=1
#     if i % 2 != 0:
#         continue
#     print(i)
    
    
    
'''⁠Print numbers from 1 to 30, but skip numbers divisible by 3.'''
# i=0
# while i<30:
#     i+=1
#     if i%3==0:
#         continue
#     print(i)  

'''⁠Print numbers from 1 to 50, but skip numbers divisible by both 3 and 5.'''
# i=0
# while i<50:
#     i+=1
#     if i%3==0 or i%5==0:
#         continue
#     print(i)
    
    
'''⁠Print the multiplication table of a number, but skip the 5th multiplication'''
# num=int(input("enter the number"))
# i=0
# while i<10:
#    result=num*i
#    if result%5==0:
#        continue
#    print(i,"*",num,"=",result)
#    i+=1   
 

# for loop
# for variable in sequence
# statements

# a=[10,20,30,40,50]
# for i in a:
#     print("hello world")
#     print(i)

# a=[1,2,3,4,5]
# sum=0
# for i in a:
#     sum+=i
#     print(sum)

# a=[1,2,3,4,5,6,7,8,9,10]
# num=int(input("enter the number:"))
# for i in a:
#     print(num,"*",i,"=",num*i)

# print(list(range(10)))# 0....9stop
# print(list(range(15)))
# print(list(range(20)))
# print(list(range(1,11)))#start,end
# print(list(range(10,51)))#start,end
# print(list(range(10,13,2)))#start,end,step_size

# num=int(input("enter the number:"))
# for i in range(1,101):
#     print(num,"*",i,"=",num*i)
    
    
    
# num=int(input("enter the number:"))
# for i in range(10,0,-1):
#     print(num,"*",i,"=",num*i)
    
# for i in range(1,10):
#     if i==6:
#         break
#     print(i)

# for i in range(1,10):
#     if i==6:
#         continue
#     print(i)

# for i in range(1,11):
#     print(i)
# else:
#         print("finished")
    
#pass
# for i in range(1,11):
#     pass

# print("hello world")
        
        
colors=["red","green","blue"]
fruits=["apple","banana","mango"]
for i in colors:
    for j in fruits:
        print(i,j)


