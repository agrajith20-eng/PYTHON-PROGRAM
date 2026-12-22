#dictonary=mapping datatype
#data stored in the key value pair
# a={}
# print(type(a))

"""#ordered datatype,multiple datatype allowed
#duplicate keys not allowed cannot have two items with same key"""
# a={"name":"ammu","age":34,"place":"calicut","name":"agrajith"}
# print(type(a))
# print(a)
# #how many items in a dictionary
# print(len(a))
# #acess values
# a={"name":"ammu","age":34,"place":"calicut"}
# print(a["name"])

# # get
# print(a.get("age"))
# #keys()-return all the keys in dictionary
# print(a.keys())
# #values()-return all keys in the dictionary

# # items()
# # items()-return all keys and values in dictionary
# print(a.items())

# #immutable datatype
# a={"name":"ammu","age":51,"place":"calicut"}

# #updation 
# a["age"]=22
# print(a)
# #update()
# a.update({"place":"kannur"})
# print(a)

# #insertion
# a={"name":"ammu","age":51,"place":"calicut"}
# a["phone"]=1234567899
# print(a)
# #update-it will update the dictrionary with the items from a given argument
# #if the items doesnot exist then it will be added
# a={"name":"ammu","age":51,"place":"calicut"}
# a.update({"mark":50})
# print(a)

# #deletion
# #pop()-specified key values deleted
# a={"name":"ammu","age":51,"place":"calicut"}
# a.pop("age")
# print(a)
# #popitem-last keyvalue deleted
# a={"name":"ammu","age":51,"place":"calicut"}
# a.popitem()
# print(a)

#del-entire dict can be delted
# a={"name":"ammu","age":51,"place":"calicut"}
# del a
# print(a)

#clear()-emptifies the items
# a={"name":"ammu","age":51,"place":"calicut"}
# a.clear()
# print(a)

#copy
# a={"name":"ammu","age":51,"place":"calicut"}
# b=a.copy()
# a["name"]="akhil"
# print(a)
# print(b)

# #loop()
# a={"name":"ammu","age":51,"place":"calicut"}
# for i in a:#name age place
#     print(i)
#     print(a[i])

# a={"name":"ammu","age":51,"place":"calicut"}
# for i in a.values():
#     print(i)
    
# a={"name":"ammu","age":51,"place":"calicut"}
# for i in a.items():
#     print(i)
   
# a={"name":"ammu","age":51,"place":"calicut"}
# for i,j in a.items():#name age place
#     print(i,"=",j)
    
# a={"name":"ammu","age":51,"place":"calicut"}
# keys=list(a.keys())
# #print(keys)
# for i in range(len(keys)):
#     print(keys[i],a[keys[i]])


# #nested dictionary
# family={
#     "child":{"name":"akhil","dob":1996},
#     "child2":{"name":"jaba","dob":1997},
#     "child3":{"name":"akhi","dob":1998}
#     }
# #print(family)
# print(family["child2"])
# print(family["child2"]["dob"])

"""dictionary comprehension-is a short and simple way to create a dictionary in
single line of code"""
#dictionary={key:value for items in iterable if condition=true}
# square={x:x*2 for x in range(1,6)}
# print(square)

# names=["alice","anu","raj"]
# marks=[10,20,30]
# result={names[i]:marks[i] for i in range(len(names))}
# print(result)


numbers=[1,2,3,4,5,6,7,8,9,10]
square={x:x*2 for x in numbers if x%2==0}
print(square)