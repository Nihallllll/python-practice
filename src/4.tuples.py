# tuples are ordered but "immutable" collections 

tup = (2,3,4)
print(tup)
print(tup[2])

# but since the tuple are immutable we cannot do below
# tup[2] = 5;
# print(tup[2]) # ERROR 

# !important 
# How do we create a tuple with single element ??
tup = (3,) # like this 

print(tup)

# tuple unpaking
tup =(1,2,4)
a ,b, c = tup
print(a,b,c)