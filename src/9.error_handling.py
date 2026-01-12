# while True :
#     try:
#         a = float(input("Number 1 : "))
#         b = float(input("Number 2 : "))
#         print(f"The result is {a/b}")
#     except ValueError:
#         print("Please dont do this ")
#     except ZeroDivisionError:
#         print("stop it get some help")
#     except Exception as e:
#         print(f"the error is : ",e)


# raise a error
a = float(input("Number 1 : "))
b = float(input("Number 2 : "))
if(a <= 0  or b <= 0):
    raise ValueError("mat kr bawa")


