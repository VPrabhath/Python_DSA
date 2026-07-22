'''Square pattern'''
# n = 5
# for i in range(n):
#     for j in range(n):
#         print("*",end =" ")
#     print()
'''right angle triangle pattern'''
n = 5
# for i in range(n):
#     for j in range(i+1):
#         print("*",end =" ")
#     print()
'''inverted right angle traiangle'''
# n = 5
# for i in range(n):
#     for j in range(n-i):
#         print("*",end =" ")
#     print()
'''diamond pattern'''
# n = 5
# for i in range(n):
#     for j in range(n-i): 
#         print(" ",end =" ")
#     for k in range(2*i+1):    
#         print("*",end = " ")
#     print()
# for i in range(n-1,-1,-1):
#     for j in range(n-i): 
#         print(" ",end =" ")
#     for k in range(2*i+1):    
#         print("*",end = " ")
#     print()
'''Aramstrong number'''
# n = int(input("enter the number:"))
# sum = 0
# temp = n
# while temp > 0:
#     digit = temp % 10
#     sum += digit ** 3
#     temp //= 10
# if sum == n:
#     print("Armstrong ")
# else:
#     print("Not Armstrong")
'''Hollow Square Pattern'''
# n = 5
# for i in range(n):
#     for j in range(n):
#         if i == 0 or i == n-1 or j == 0 or j == n-1:
#             print("*",end =" ")
#         else:
#             print(" ", end = " ")
#     print()
'''Pascal triangle'''
# n = 5
# for i in range(n):
#     for j in range(n-i): 
#         print(" ",end =" ")
#     for k in range(i):    
#         print(k+1  ,end =" ")
#     for z in range(i+1):
#         print(z+1,end =" ")
#     print()
