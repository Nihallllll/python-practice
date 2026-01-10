# this below is how normally a for loop is written  
# data = []
# for i in range(1,3):
#     data.append(i)


# but if we use list comprehension

data = [i for i in range(30)]
print(f" data without condition :\n {data}")     

data = [i for i in range(30) if i % 2 == 0]
print(f" data with condition :\n {data}")

data = [ "even" if i%2 == 0 else "odd" for i in range(30)]
print(f" data with condition number 2 :\n {data}")

text = "pao,bhaji,masala"
print(f"{text.split(",") , {",".join(["pao","bhaji"])}}")