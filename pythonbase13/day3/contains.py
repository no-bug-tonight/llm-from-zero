# heigh = 8848860
# i = 0.1
# count = 0
# flag =True
# while flag:
#     if i < heigh:
#         i = i * 2
#         count += 1
#     else:
#         flag = False
# print(count)
from pty import spawn

from day2.type_change import count

# 随机数
# import random
# print(random.randint(1,11))

# str
# str1 = "Nancy"
# print(str1.index("c"))
# print(str1[4])


# 切片
# list1 = [23,5,6,7,8]
# # print(list1[::-1])
#
# # 反取7，6，5
# new_list = list1[-2:-5:-1]
# print(new_list)

# str = "abcdefghijklmn"
# print(str[:6])
# print(str[-1:-4:-1])
# print(str[3:9])
# print(str[::2])
# print(str[::-1])

# count = 0
# str = "Hello World"
# # for i in str:
# #     if i == "l":
# #         count += 1
# # print(count)
# print(str.count("l"))


# str = "hello world python programming"
# str_list = str.split(" ")
# print(str_list)

# str = "hello world python programming"
# str_list = str.split(" ")
# print(str_list)
# new_str = [i.capitalize() for i in str_list]
# print(new_str)
# print(str_list)
# for i in str_list:
#      i.capitalize()
# new_list = " ".join(str_list)
# print(new_list.title())

# list2  = [10,20,30,40,50】
# print(list("hello"))
# new_list = [i for i in range(11)]
# str = "1,2,3,4,5,6,7,8,9,10"
# new_str_list = str.split(",")
# new_str_list2 = [int(i) for i in new_str_list]
# new_str_list3 = [i for i in new_str_list2 if i%2!=0]
# print(new_str_list3)

import random
# list1 = [1,2,4,6]
# print(list1.index("hah"))

# numbers = [3, 1, 4, 1, 5, 9]
# numbers.sort(reverse=True)
# print(numbers[2])
# homework

# def str_info():
#     get_str = input("enter str;")
#     len_str = len(get_str)
#     start_word = get_str[0]
#     end_word = get_str[len_str-1]
#     str = "python"
#     isinclude = str in start_word
#     return len_str,isinclude,start_word,end_word
# print(str_info())



# scores = [85, 92, 78, 90, 88, 76, 95, 89]
# scores1 = scores[:]
# scores1.append(84)
# print(scores1)
# scores2 = scores[:]
# scores2.insert(3,82)
# print(scores2)
# scores3 = scores[:]
# scores3.remove(76)
# print(scores3)
# scores4 = scores[:]
# scores4.sort()
# print(scores4)
# scores5 = scores[:]
# print(f"macscore:{max(scores5)}\tmin:{min(scores5)}")













# flag =True
# students = []
# scores = []
# count =0
# while flag:
#     name = input("enter name:")
#     score = float(input("enter score:"))
#     students.append(name)
#     scores.append(score)
#     count+=1
#     if count == 5:
#         flag = False
# def score_info(students, scores):
#     name_score = list(zip(students, scores))
#     max_score = [max(score) for score in scores]
#     count = [x+1 for x in name_score if x[1] <60 ]
#     low_score = [name[name] for name in name_score if name[1] < 60 ]
#
#     # for  i in name_score:
#     #     print(f"{i[0]} : {i[1]}分")
#     #     if i[1] > max_score:
#     #         max_score = i[1]
#     #         print(f"{i[0]}\t{max_score}分")
#     #     if i[1] < 60:
#     #         low_score.append(i[0])
#     #         count +=1
#     print(f"不及格人数{count}个")
#     avg = sum(scores) / len(scores)
#     print("平均分:%.1f"%avg)
# score_info(students, scores)

from functools import reduce

nums = [1, 2, 3, 4]

result = reduce(lambda total, x: total + x, nums)

print(result)


