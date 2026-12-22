#int,float,complex,string,list,tuple
#set-unordered datatype,duplicate not allowed
#multiple datatypes allowed
#unchangeble-set items are unchangeble,meaning that we cannot change the items
#the items but you can and remove items
# a={10,20,30,40,50,60,40,30,30,67.7,"apple",5+3j}
# print(type(a))
# print(a)

#the value false and 0 are considered as the same value in the sets
#and it is treated as duplicates
#the value true and 1 are considered as the same value in the sets
#and it is treated as duplicates
# a={150,30,40,20,89,1,True,False,0}
# print(a)

#access item
# a={150,30,40,20,89,1,True,False,0}
# print(a)
# for i in a:
#     print(i)
#     # print(len(a))

# #add items
# fruits={"banana","orange","apple"}
# fruits.add("cherry")
# fruits.add("carrot")
# print(fruits)

# #update-to all items from another set into current set
# fruits={"banana","orange","apple"}
# a={10,20,30}
# fruits.update(a)
# print(fruits)
# print(a)
#add any iterable-
# fruits={"banana","orange","kiwi"}
# a={10,20,30}
# fruits.update(a)
# print(fruits)

# #delete items
# #remove
# specified items removed
# fruits={"banana","orange","kiwi","cherry"}
# fruits.remove("orange")
# print(fruits)

#discard
# #if the items to remove does not exist it will not raise an error
# fruits={"banana","orange","kiwi","cherry"}
# fruits.discard("orange")
# print(fruits)

#pop()
# this is the method will not remove random item so you cannot sure what item
# that gets remove 
# the return value of the pop() method is the remove of items

# fruits={"banana","orange","kiwi","cherry"}
# c=fruits.pop()
# print(fruits)
# print(c)

# #del-entire set can be deleted
# fruits={"banana","orange","kiwi","cherry"}
# del fruits
# print(fruits)


#clear()-emptifies the set
# fruits={"banana","orange","kiwi","cherry"}
# print.clear()
# print(fruits)

#union()-returns a new set with all items of both side
# a={10,20,30,40}
# b={40,60,70,80}
# d={100,200}
# # c=a.union(b)
# c=a.union(b,d)
# print(c)

# #|-instead of the union method
# a={10,20,30,40}
# b={40,60,70,80}
# d={100,200}
# print(a|b|d)

#intersection()-return a new set that only contains the items that are
#present in the both sets
# a={10,20,30,40}
# b={40,60,70,80}

# c=a.intersection(b)
# print(c)

# #&
# a={10,20,30,40}
# b={40,60,70,80}
# print(a&b)

# #difference
# a={10,20,30,40}
# b={40,60,70,80}
# c=b.difference(a)
# print(c)

# a={10,20,30,40}
# b={40,60,70,80}
# print(a-b)

# #symmetric difference
# a={10,20,30,40}
# b={40,60,70,80}
# c=b.symmetric_difference(a)
# print(c)

#^
# a={10,20,30,40}
# b={40,60,70,80}
# print(a^b)"""

"""diff between intersection and intersection update
diff between difference and difference update
diff between symmetric difference and symmetric difference update"""

# a={10,20,30,40}
# b={40,60,70,80}
# a.intersection(b)
# print(a)

"""it will also keep only the common values,but it will change the orginal set
instead of returning a new set"""
# a={10,20,30,40}
# b={40,60,70,80}
# a.intersection_update(b)
# print(a)

#copy()
# a={10,20,30}
# b=a.copy()
# a.add(100)
# print(a)
# print(b)

"""disjoint()-returns true if none of the items are present in the both items"""
# a={10,20,30}
# b={40,50}
# c=a.isdisjoint(b)
# print(c)

# not supported
# a={10,20,30}
# b={80,90,70}
# print(a+b)

#issubset()-return true if all the items in the set exist in the specified set
#otherwise false
# x={"a","b","c"}
# y={"f","g","a","b","c"}
# z=x.issubset(y)
# print(z)

# x={"a","b","c"}
# y={"f","g","a","b","c"}
# z=x.issubset(y)
# print(z)

"""issuperset-returns true if all items in the specified set exist in the original set"""
# x={"a","b","c"}
# y={"f","g","a","b","c"}
# z=y.issuperset(x)
# print(z)

# x={"a","b","c"}
# y={"f","g","a","b","c"}
# z=y>=x
# print(z)

#frozenset-immutable version of a set
x=frozenset({"apple","mango","orange"})
print(type(x))
print(x)