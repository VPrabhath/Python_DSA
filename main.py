# print("V.Prabhath\n"* 3)
# print("v.prabhath\nv.prabhath")
# print("\\tcurrent\\new\\folder")
''' / is the escape character'''
# print(r"\tcurrent\new\folder")
'''write a function to find odd or even'''
# def main():
#     if n % 2 == 0:
#         print("even")
#     else:
#         print("Odd")
# n = int(input("enter the value:"))
# main()
# dict = {
#     "name" : "Prabhath",
#     "gender" : "male",
#     "age" : 20,
#     "courses" : ["python","java","datascience"]
# }
# dict["age"] = 21
# dict.update({"name":"Variganji Prabhath"})
# print(dict)
# print(dict["name"])
# print(dict.get("name"))
# print(dict.keys())
# print(dict.values())
# print(dict.items())
'''*args'''
# def count(*args):
#     print(type(args))
# count(1,2,3,4,5)
'''**kwargs'''
# def dicts(**kwargs):
#     print(type(kwargs))
# dicts(name = "prabhath",age = 20,gender = "male")
'''default parameters should be at last and unknown parameters should be frist  '''
# def default(gender,age,name="prabhath"):
#     print(name,age,gender)
'''OOPS'''
# l = [1,2,3]
# s = "string"
# len(s)
# len(l)
'''4 Pillars of OOPS'''
# Encapsulation:
# Abstraction:
# Inheritance:
# Polymorphism:
# x = "sriram"
# x = x[1:-1]
# x = x[::-1]
# print(x)
# while True:
#     print("hi")
# n = int(input())
# sum = 0
# for i in range(1,n):
#     sum+= i
# print(sum)
# n = int(input())
# sum = 0
# while n > 0:
#     sum+= n
#     n-=1
# print(sum)