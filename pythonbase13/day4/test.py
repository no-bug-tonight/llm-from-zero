# # # tuole
# # # tuple1  = 1,
# # # print(type(tuple1)) # tuple类型
# # # tuple2 =(1,2,3,4)
# # # #  空
# # # tuples = tuple()
# # from decimal import Decimal
# #
# # from day2.type_change import count
# #
# # # 集合 set()，{}包围。可以去重
# # # print((set_num:={1,2,3,4}))
# # # print((set_num:={"python","java","JavaScript","Go"}))
# #
# #
# # # print([x for x in set([1,3,2,3,1,4,5,2,1])])
# # # # 解包+*语言
# # # print(num:=[*set([1,3,2,3,1,4,5,2,1])])
# # #
# # # nums  = {}
# # #
# # # lists = [i for i in num if not (i in num or nums.append[i])]
# # # print(({"小明","小红","小刚","小丽"} | {"小刚","小丽","小强","小美"}))
# # # print(({"小明","小红","小刚","小丽"} & {"小刚","小丽","小强","小美"}))
# # # print(({"小明","小红","小刚","小丽"} - {"小刚","小丽","小强","小美"}))
# # #
# # #
# # # print((num:=(1 and None)))
# # # print((num:=(1 or None)))
# #
# # # print((result:=(a if 16 >= 18 and 17 < 60 else b) ))
# #
# # # 字典解包
# # # print((dict_num:={**{1:2,3:5,7:8},**{2:5}}))
# #
# # # text = "hello world hello python world hello "
# # # # text_set_list = list(set(text))
# # # # print(text_set_list)
# # # # count_hello = text.count("hello")
# # # # count_world = text.count("world")
# # # # count_python = text.count("python")
# # # # dict_world = {"hello":count_hello, "world":count_world,"count_python":count_python}
# # # # print(dict_world)
# # # print({word: (count := text.count(word)) for word in ("hello", "world", "python")})
# import decimal
# grades = {
#     "张三":[85,90,88],
#     "李四":[78,82,80],
#     "王五":[92,95,89]
# }

# print(grades.items())
# student_score = {x[0]:(sum(x[1]),float(Decimal(sum(x[1])/len(x[1])).quantize(Decimal("0.00")))) for x in grades.items()}
# print(student_score)
# max_student = max(student_score.items(),key = lambda x : x[1][1])
# print(max_student)
# # # # homework
# # #
# point = (0,0)
# point_y = list((point[0],point[1]+x) for x in range(1,6))
# # print(point_y)
# # print(len(point)-1)
# for i in point_y:
#     print(*i)
# point_x = list((point_y[y][0]+y, point_y[len(point_y)-1][1]) for y in range(1,4))
# # print(point_x)
# for j in point_x:
#     print(*j)
# #
# #
# from day2.type_change import count
# #
# numbers = [12, 8, 15, 8, 22, 12, 8, 30, 15, 25, 22, 18]
# # not_repeat = [i for i in numbers if numbers.count(i) ==1]
# print(set(numbers) - set(i for i in numbers if not numbers.count(i)==1))
# print(max(numbers,key =lambda x: numbers.count(x)),numbers.count(max(numbers,key =lambda x: numbers.count(x))))
# print(max(set(numbers)),min(set(numbers)))
# # repeat_max =
#
# # inventory = {
# #         "苹果": {"价格": 5, "库存": 100},
# #         "香蕉": {"价格": 3, "库存": 150},
# #         "橙子": {"价格": 4, "库存": 80},
# #         "葡萄": {"价格": 8, "库存": 60}
# #     }
#
def fruit_fun():
    inventory = {
        "苹果": {"价格": 5, "库存": 100},
        "香蕉": {"价格": 3, "库存": 150},
        "橙子": {"价格": 4, "库存": 80},
        "葡萄": {"价格": 8, "库存": 60}
    }
    for item in inventory.items():
        print(*item)
    total_money ={i[0]:list(i[1].values())[0]*list(i[1].values())[1] for i in inventory.items()}
    print(total_money)
    buy_fruit = input("enter fruit name:")
    buy_num = int(input("enter fruit number:"))
    flag = True
    match buy_fruit:
        case "苹果":
            if buy_num < [i[1]["库存"] for i in inventory.items() if i[0] == "苹果"][0]:
                [i[1]["库存"] for i in inventory.items() if i[0] == "苹果"][0] -= buy_num
            else:
                flag = False
        case "香蕉":
            if buy_num < [i[1]["库存"] for i in inventory.items() if i[0] == "香蕉"][0]:
                [i[1]["库存"] for i in inventory.items() if i[0] == "苹果"][0] -= buy_num
            else:
                flag = False
        case "橙子":
            if buy_num < [i[1]["库存"] for i in inventory.items() if i[0] == "橙子"][0]:
                [i[1]["库存"] for i in inventory.items() if i[0] == "橙子"][0] -= buy_num
            else:
                flag = False
        case "葡萄":
            if buy_num < [i[1]["库存"] for i in inventory.items() if i[0] == "橙子"][0]:
                [i[1]["库存"] for i in inventory.items() if i[0] == "葡萄"][0] -= buy_num
            else:
                flag = False
        case _:
            print("暂无此水果")
    if flag:
        print("购买成功")
    else:
        print("库存不足")
    print(f"{min(inventory, key=lambda i: inventory[i]["库存"])}")
fruit_fun()
