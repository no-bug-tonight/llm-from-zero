# print(type("name"))
#
# type()查类型
# #数字类型向上转型（隐转）
# print(type(1 + 0.5)) # float
# print(type(int("1")))
#
# #bool是int的子类
# print(isinstance(True,int)) #True
#
# #强转
# print(int(0.5))
from multiprocessing.util import get_temp_dir
from sys import flags

# f_price = float(input("f_price:"))
# h_price = input("h_price:")
# print(f"f:{f_price}/斤\th:{h_price},so total {f_price*5}")

# 导入decimal计算浮点数 decimal用的时候需要传入一个字符串，便可以静密计算
# from decimal import Decimal
# a = Decimal("0.56")
# b = Decimal("0.67")
# print(a+b)
# print(type(a))
# print(type(b))

# 算术运算符
# + - * // / %

# 逻辑运算符
# print(((2>3)|(5>1))) # 或运算与or相同
# print((2>3)&(5>1)) # 与运算 与and同理

# get_number = int(input("input:"))
# if get_number % 2 != 0 and  (get_number % 3 == 0 or get_number % 5 == 0):
#     print("True")
# else:
#     print("False")
# # 真值判断：非空代表真，非零，true，还有非空的容器即为True；其他的东西都为false
#


# get_number = int(input("enter_number:"))
# if get_number % 2 :
#     print("old_number")
# else:
#     print("even_number")

# score = int(input("enter_score:"))
# if score > 0:
#     if 90<=score<=100:
#         print("A")
#     elif 80<=score<=89:
#         print("B")
#     elif 70<=score<=79:
#         print("C")
#     elif 60<=score<=69:
#         print("D")
# else:
#     print("输入不正确")
#
# from decimal import Decimal
# num1  = Decimal("12.3")
# num2 = Decimal("12.3")
# print(num1+num2)

# 打印五次
# for i in range(5):
#     print("我爱python")
# # 打印1到10
# for j in range(1,10):
#     print(j)
# 求和
# sun =0
# for i in range(1,101):
#     sun+=i
# print(sun)
# # 打印奇数
# for j in range(1,21):
#     if j %2!=0:
#         print(j)
# sum = 0
# for i in range(101):
#     sum = sum+i
# print(sum)

# count  = sum(range(0,101))
# print(count)

# count = 0
# for i in range(101):
#     if i % 3 == 0:
#         print(i)
#         count += 1
#         count += i
# print(count)
# 多重for循环
# for i in range(1,10):
#     for j in range(1,i+1):
#         print(f"{i}*{j} = {i*j}\t",end="")
#     print()
# for i in range(100,201):
#     if i % 5 ==0 and i % 7 == 0:
#         print(i)
#         break

# homework
# year = int(input("enter year: "))
# if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
#     print("闰")
# else:
#     print("平")
# result = 1
# for i in range(1,11):
#     result*=i
# print(result)

# temp = float(input("enter temp:"))
# se = (temp-32)*5/9
# print("%.2f"%se)


# num1 = int(input("enter number:"))
# num2 = int(input("enter number:"))
# for i in range(num1,num2):
#     if i % 2 == 0:
#         print(i)

# import math
# flag = True
# num = int(input("enter number:"))
# for i in range(3,int(math.sqrt(num)+1),2):
#     if num%i==0:
#         flag = False
# if flag:
#     print("!质")
# else:
#     print("质")


# print(4**0.5)

count = 1
i = 1
flag = True
while flag:
    if i < 10:
        count*=i
        i+=1
    else:
        flag = False
print(count)








