# # """
# # 字符串拼接 用括号来
# # """
# # from functools import reduce
# #
# # # #方法一
# # # str = ("hahhahhah"
# # #        "hahhahah")
# # # # 方法二
# #
# # # lambda 匿名函数
# # # list2 = [1,4,6,8,3]
# # # inventory = {
# # #        "苹果": {"价格": 5, "库存": 100},
# # #        "香蕉": {"价格": 3, "库存": 150},
# # #        "橙子": {"价格": 4, "库存": 80},
# # #        "葡萄": {"价格": 8, "库存": 60}
# # # }
# # # result = reduce(lambda x, y: x*y, list2)
# # # result2 = max(list2,key = lambda x:inventory.items()["价格"][x] )
# # # print(result)
# # # print(result2)
# # # 求odd与even和
# # flag = input("请选择类型：True为+，False为——")
# # list_one = []
# # for _ in range(1,10):
# #        a = int(input("请输入一个数"))
# #        list_one.append(a)
# # def calculate(lists,flags):
# #        odd_count = 0
# #        even_count = 0
# #        if flag:
# #               for i in lists:
# #                      if i % 2 == 0:
# #                             odd_count += i
# #                      if i % 2 == 1:
# #                             even_count += i
# #        else:
# #               for i in lists:
# #                      if i % 2 == 0:
# #                             odd_count -= i
# #                      if i % 2 == 1:
# #                             even_count -= i
# #
# #        return odd_count, even_count
# # result = calculate(list_one,flag)
# # print(result)
# # def outer():
# #        global num
# #        num = 1
# #        num2 = 2
# #        def inner():
# #                nonlocal num2
# #                num2 = num2 + 1
# #                return num2
# #        return inner
# # get_number =outer()()
# # print(get_number)
# # def greet_name(name):
# #     print(f"Hello, {name}!")
# # greet_name("Nancy")
# from day3.contains import result
#
#
# # def add(a, b):
# #     return a + b
# # result = add(1, 2)
# # print(result)
#
# # def power(base, exponent=2):
# #     return base ** exponent
# # result1 = power(3)
# # print(result1)
# # result2 = power(3, 3)
# # print(result2)
#
# def count_chars(s):
#      return dict([(i,list(s).count(j)) for i in list(s) for j in list(s)])
# print(count_chars("hello world"))




a = 5
b = 6
a,b =b,a
print(a,b)
# def remove_duplicates(lst):
#     new_list = lst[:]
#     for i in new_list:
#         if new_list.count(i) > 1:
#             new_list.remove(i)
#     print()
# remove_duplicates([3, 1, 2, 3, 4, 2, 1])

