# 文件操作
# 文件的路径：相对与绝对
# 文件的操作步骤：open,r/w ,close
from idlelib.iomenu import encoding

from day3.contains import result

# r = open("input.txt",mode="r+",encoding="utf-8")
# w = open("output.txt",mode="w+",encoding="utf-8")
# result = r.read()
# w.write(result)
# print(result)
# r.close()


# 读取二进制文件与copy
# r = open("test.txt",mode="r",encoding="utf-8")
# w = open("output.txt",mode="w",encoding="utf-8")
# while True:
#     line = r.readline()
#     if line == "":
#         break
#     w.write(line)


# with open的操作
# with open("test.py.txt", mode="r",encoding="utf-8") as f:
#     data = f.readlines()
#     print(data)

# os的操作
import os
# 删除操作
os.remove("test.java")
# 获取当前的路径
print(os.getcwd())
# 创建文件夹
os.mkdir("test")


