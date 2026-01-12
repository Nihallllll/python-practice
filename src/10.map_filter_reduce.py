from functools import reduce
def mul(x):
    return x*x

def remains(x):
    return x < 3
a =[1,2,3,4,5]

l1 = list(map(mul,a))
print("map",l1)
l2= list(filter(remains,a))
print("filter",l2)
l3 = reduce(lambda x,y:x+y,a)
print("reduce",l3)

