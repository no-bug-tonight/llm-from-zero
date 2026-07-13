### 1. 变量交换与对象身份

给定：

```python
a = [1, 2]
b = a
c = a[:]
a.append(3)
```

要求：

- 打印 `a`、`b`、`c` 的值。
- 打印 `id(a) == id(b)` 和 `id(a) == id(c)` 的结果。
- 用自己的话解释 `==` 和 `is` 的区别。

补充练习：

- 使用 `copy.copy()` 和 `copy.deepcopy()` 对嵌套列表做同样实验。
- 新增方法：`copy.deepcopy()`。

### 2. 进制转换小工具

写一个函数 `show_base(n)`，输入一个整数，返回如下字典：

```python
{
    "decimal": 42,
    "binary": "0b101010",
    "octal": "0o52",
    "hex": "0x2a"
}
```

要求：

- 使用 `bin()`、`oct()`、`hex()`。
- 再输出一版不带前缀的结果。
- 使用 f-string 格式化输出成表格。

补充练习：

- 用 `format(n, "b")`、`format(n, "o")`、`format(n, "x")` 再实现一遍。
- 新增方法/语法：`format(value, spec)`。

### 3. 收银小票格式化

给定商品数据：

```python
items = [
    ("apple", 3, 5.5),
    ("banana", 12, 2.0),
    ("milk", 2, 13.8),
]
```

要求：

- 输出商品名、数量、单价、小计。
- 商品名左对齐，数字右对齐。
- 总价保留 2 位小数。

建议使用：

- f-string 对齐：`{name:<10}`、`{price:>8.2f}`。
- `sum()`。

补充练习：

- 总价超过 100 打 9 折。
- 用三目运算符生成优惠提示。

### 4. 输入解析与类型转换

写一个函数 `parse_user(text)`，输入字符串：

```text
Tom,18,1.75
```

返回：

```python
{"name": "Tom", "age": 18, "height": 1.75}
```

要求：

- 使用 `split()`。
- 使用 `int()`、`float()`。
- 如果字段数量不等于 3，返回 `None`。

补充练习：

- 支持输入前后有空格，例如 `" Tom , 18 , 1.75 "`。
- 新增方法：`str.strip()`。

## 第二组：分支、循环与控制流

### 5. BMI 等级判断

写函数 `bmi_level(weight, height)`。

要求：

- BMI = 体重 kg / 身高 m 的平方。
- 返回 BMI 数值和等级。
- 使用 `if / elif / else`。

参考等级：

- 小于 18.5：偏瘦
- 18.5 到 24：正常
- 24 到 28：偏胖
- 大于等于 28：肥胖

补充练习：

- 对 `height <= 0` 的情况返回 `"invalid"`。
- 用 `round(bmi, 2)` 保留两位小数。

### 6. 星期转换器

写函数 `weekday_name(n)`，输入 1-7，返回星期一到星期日。

要求：

- 用 `match case` 实现。
- 不在 1-7 范围内返回 `"未知"`。

补充练习：

- 再用字典实现一遍，对比两种写法。
- 新增方法：`dict.get(key, default)`。

### 7. 猜数字判定器

写函数 `guess_check(answer, guesses)`。

输入：

```python
answer = 37
guesses = [10, 50, 37, 40]
```

要求：

- 逐个判断猜测值。
- 猜小了返回提示 `"too small"`。
- 猜大了返回提示 `"too big"`。
- 猜中后立刻停止循环。
- 如果所有数字都没猜中，返回 `"not found"`。

必须使用：

- `for else`
- `break`

### 8. 质数判断

写函数 `is_prime(n)`，判断一个整数是否是质数。

要求：

- 小于 2 返回 `False`。
- 使用循环判断是否有因子。
- 使用 `for else` 表达“没有被任何数整除”。

补充练习：

- 只遍历到 `int(n ** 0.5) + 1`。
- 新增内置函数：`any()`，再用 `not any(...)` 改写一版。

### 9. 文本菜单循环

写一个命令行菜单：

```text
1. 添加学生
2. 查看学生
3. 删除学生
0. 退出
```

要求：

- 使用 `while True`。
- 使用 `break` 退出。
- 暂时没有实现的功能用 `pass` 占位。

补充练习：

- 把每个菜单功能拆成函数。
- 用字典保存菜单编号和函数的对应关系。

## 第三组：列表、字符串、元组

### 10. 成绩清洗

给定：

```python
scores = [" 89", "100", "76 ", "bad", "59", ""]
```

要求：

- 去掉前后空格。
- 只保留能转换为整数的内容。
- 返回整数列表 `[89, 100, 76, 59]`。
- 返回及格人数、最高分、最低分、平均分。

建议使用：

- `strip()`
- `str.isdecimal()`
- `max()`、`min()`、`sum()`、`len()`

补充练习：

- 用列表推导式改写。
- 平均分保留 1 位小数。

### 11. 字符串统计器

写函数 `analyze_text(text)`，返回一个字典：

```python
{
    "letters": 字母数量,
    "digits": 数字数量,
    "spaces": 空白数量,
    "others": 其他字符数量
}
```

要求：

- 使用 `isalpha()`、`isdigit()`、`isspace()`。
- 遍历字符串完成统计。

补充练习：

- 使用 `casefold()` 做无大小写比较，统计某个单词出现次数。
- 新增方法：`str.casefold()` 比 `lower()` 更适合做无大小写比较。

### 12. 文件名批量处理

给定：

```python
files = ["001_report.txt", "002_data.csv", "003_note.txt", "readme.md"]
```

要求：

- 找出所有 `.txt` 文件。
- 去掉开头的数字编号和下划线。
- 返回 `["report", "note"]`。

建议使用：

- `endswith()`
- `removeprefix()`
- `removesuffix()`
- `split("_", 1)`

补充练习：

- 支持编号长度不固定，例如 `"10086_log.txt"`。

### 13. 列表去重但保留顺序

写函数 `unique_keep_order(items)`。

输入：

```python
[3, 1, 3, 2, 1, 5]
```

输出：

```python
[3, 1, 2, 5]
```

要求：

- 不能直接用 `set(items)`，因为会丢失原顺序。
- 使用一个集合记录已经出现过的元素。

补充练习：

- 用 `dict.fromkeys(items)` 一行实现。
- 新增方法：`dict.fromkeys()`。

### 14. 二维列表转置

给定矩阵：

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
]
```

输出：

```python
[
    [1, 4],
    [2, 5],
    [3, 6],
]
```

要求：

- 先用嵌套循环实现。
- 再用 `zip(*matrix)` 实现。

补充练习：

- 思考 `*matrix` 在这里做了什么。
- 新增函数：`zip()` 配合 `*` 解包。

### 15. 排序练习：按多个条件排序

给定：

```python
students = [
    ("Tom", 18, 89),
    ("Lucy", 17, 95),
    ("Jack", 18, 95),
    ("Bob", 16, 70),
]
```

要求：

- 按成绩从高到低排序。
- 成绩相同按年龄从小到大排序。
- 返回排序后的列表。

建议使用：

- `sorted()`
- `key=lambda x: (-x[2], x[1])`

补充练习：

- 使用 `operator.itemgetter()` 改写部分排序逻辑。
- 新增标准库：`operator.itemgetter`。

## 第四组：字典、集合、推导式

### 16. 单词频率统计

写函数 `word_count(text)`。

输入：

```python
"Python is good, python is simple."
```

要求：

- 忽略大小写。
- 去掉英文逗号和句号。
- 返回每个单词出现次数。

建议使用：

- `casefold()`
- `replace()`
- `split()`
- 字典 `get()` 或 `setdefault()`

补充练习：

- 使用 `collections.Counter` 实现。
- 新增标准库：`collections.Counter`。

### 17. 两个班共同学生

给定：

```python
class_a = {"Tom", "Lucy", "Jack", "Bob"}
class_b = {"Lucy", "Bob", "Alice"}
```

要求：

- 求两个班共同学生。
- 求只在 A 班的学生。
- 求只在一个班出现的学生。
- 判断 A 班是否包含 `"Tom"`。

必须使用：

- `&`
- `-`
- `^`
- `in`

补充练习：

- 用 `intersection()`、`difference()`、`symmetric_difference()` 再写一遍。

### 18. 商品库存合并

给定：

```python
stock_a = {"apple": 10, "banana": 5}
stock_b = {"banana": 8, "orange": 12}
```

要求：

- 合并两个库存。
- 相同商品数量相加。
- 输出 `{"apple": 10, "banana": 13, "orange": 12}`。

建议使用：

- `dict.get(key, 0)`
- `items()`

补充练习：

- 使用 `collections.defaultdict(int)` 实现。
- 新增标准库：`collections.defaultdict`。

### 19. 数据分组

给定学生信息：

```python
students = [
    {"name": "Tom", "class": "A", "score": 89},
    {"name": "Lucy", "class": "B", "score": 95},
    {"name": "Jack", "class": "A", "score": 70},
    {"name": "Alice", "class": "B", "score": 88},
]
```

要求：

- 按班级分组。
- 返回：

```python
{
    "A": ["Tom", "Jack"],
    "B": ["Lucy", "Alice"]
}
```

建议使用：

- `setdefault()`

补充练习：

- 同时计算每个班平均分。
- 用 `defaultdict(list)` 改写。

### 20. 字典视图对象观察

给定：

```python
d = {"a": 1, "b": 2}
keys = d.keys()
d["c"] = 3
```

要求：

- 打印 `keys`，观察是否包含 `"c"`。
- 解释 `keys()`、`values()`、`items()` 返回的不是普通列表，而是动态视图对象。

补充练习：

- 使用 `list(d.keys())` 固定当前快照。
- 新增概念：字典视图对象会随原字典变化。

## 第五组：函数与参数设计

### 21. 安全求平均值

写函数 `safe_average(numbers, default=None)`。

要求：

- 空列表返回 `default`。
- 非空返回平均值。
- 函数必须有文档字符串。

补充练习：

- 用 `help(safe_average)` 查看说明。
- 打印 `safe_average.__doc__`。

### 22. 参数类型练习

写函数：

```python
def build_profile(name, age, /, city="unknown", *, tags=None, **extra):
    ...
```

要求：

- `name` 和 `age` 必须用位置传参。
- `tags` 必须用关键字传参。
- `extra` 接收其他信息。
- 返回一个字典。

需要理解：

- `/` 强制位置参数。
- `*` 强制关键字参数。
- `**extra` 收集多余关键字参数。

补充练习：

- 如果 `tags is None`，在函数内部设置为 `[]`。
- 思考为什么默认值不要直接写成 `tags=[]`。

### 23. 不修改原列表

写函数 `add_score(scores, value)`。

要求：

- 返回添加新成绩后的新列表。
- 不允许修改传入的原列表。

测试：

```python
old = [80, 90]
new = add_score(old, 100)
print(old)  # 仍然是 [80, 90]
print(new)  # [80, 90, 100]
```

建议使用：

- `scores.copy()`
- 或 `scores + [value]`

补充练习：

- 如果列表里嵌套了列表，使用 `copy.deepcopy()`。

### 24. 函数组合调用

拆分实现一个成绩报表：

- `clean_scores(raw_scores)`：清洗字符串分数。
- `calc_summary(scores)`：计算最高分、最低分、平均分、及格率。
- `format_summary(summary)`：格式化为多行字符串。

要求：

- 每个函数只做一件事。
- 主流程只负责调用函数。

补充练习：

- 给每个函数写文档字符串。
- 使用 `return` 返回结果，不要在函数内部随意 `print()`。

### 25. 递归：展开嵌套列表

写函数 `flatten(data)`。

输入：

```python
[1, [2, 3], [4, [5, 6]], 7]
```

输出：

```python
[1, 2, 3, 4, 5, 6, 7]
```

要求：

- 使用递归。
- 遇到列表继续展开。
- 遇到非列表元素直接加入结果。

补充练习：

- 用 `isinstance(x, list)` 判断类型。
- 思考递归终止条件是什么。

### 26. lambda 与高阶函数

给定：

```python
products = [
    {"name": "apple", "price": 5.5, "count": 3},
    {"name": "banana", "price": 2.0, "count": 12},
    {"name": "milk", "price": 13.8, "count": 2},
]
```

要求：

- 用 `map()` 计算每个商品的小计。
- 用 `filter()` 找出小计大于 20 的商品。
- 用 `sorted()` 按小计从高到低排序。

建议使用：

- `lambda`
- `round()`

补充练习：

- 用列表推导式改写，对比可读性。

## 第六组：综合项目题

### 27. 学生管理小系统

实现一个简单学生管理系统，数据存在列表中：

```python
students = [
    {"id": "S001", "name": "Tom", "scores": [80, 90, 85]},
]
```

功能要求：

- 添加学生。
- 删除学生。
- 根据 id 查找学生。
- 修改学生成绩。
- 计算学生平均分。
- 按平均分从高到低展示学生。

必须使用：

- 列表
- 字典
- 函数
- `for else`
- `sorted(key=...)`

进阶要求：

- id 不能重复。
- 删除不存在的 id 时给出提示。
- 所有功能都拆成函数。
- 不要在计算函数里直接 `print()`，让函数返回结果。

可补充的新知识：

- `next(iterator, default)`：从可迭代对象中找第一个匹配项。
- `enumerate(iterable, start=1)`：从指定编号开始枚举。

### 28. 文本日志分析器

给定日志：

```python
logs = [
    "2026-07-01 INFO user=Tom action=login",
    "2026-07-01 ERROR user=Lucy action=pay",
    "2026-07-02 INFO user=Tom action=logout",
    "2026-07-02 ERROR user=Tom action=login",
]
```

要求：

- 统计每种级别出现次数：`INFO`、`ERROR`。
- 统计每个用户出现次数。
- 找出出现过错误的用户集合。
- 按日期分组日志。

建议使用：

- `split()`
- `partition("=")`
- `dict.setdefault()`
- `collections.Counter`
- `set`

进阶要求：

- 写一个 `parse_log(line)` 函数，把每行日志解析成字典。
- 让统计函数接收解析后的列表，而不是原始字符串。

### 29. 购物车结算

给定商品表和购物车：

```python
prices = {
    "apple": 5.5,
    "banana": 2.0,
    "milk": 13.8,
}

cart = [
    ("apple", 3),
    ("banana", 12),
    ("unknown", 1),
]
```

要求：

- 忽略商品表中不存在的商品，并记录到 `invalid_items`。
- 计算每个商品小计。
- 总价超过 100 打 9 折。
- 返回结算明细字典。

必须使用：

- `dict.get()`
- `for`
- 三目运算符
- f-string

进阶要求：

- 支持优惠券函数作为参数，例如 `discount_func(total)`。
- 练习“函数作为参数传递”。

### 30. 简易通讯录

通讯录数据结构：

```python
contacts = {
    "Tom": {"phone": "123", "tags": {"friend", "python"}},
    "Lucy": {"phone": "456", "tags": {"work"}},
}
```

功能要求：

- 添加联系人。
- 修改电话。
- 给联系人添加标签。
- 按标签查找联系人。
- 删除联系人。
- 导出为多行字符串。

必须使用：

- 嵌套字典
- 集合
- `set.add()`
- `dict.pop(key, default)`
- `items()`

进阶要求：

- 查找标签时忽略大小写。
- 使用 `casefold()`。

## 建议额外补充的高频方法和标准库

### 字符串

- `casefold()`：更适合无大小写比较。
- `partition(sep)`：按分隔符切成三段，比 `split(sep, 1)` 更稳定。
- `removeprefix()` / `removesuffix()`：明确移除前后缀。
- `zfill(width)`：数字字符串左侧补 0。
- `translate()` + `maketrans()`：批量替换字符。

### 列表与迭代

- `enumerate(iterable, start=1)`：带编号遍历。
- `zip()`：并行遍历多个序列。
- `reversed()`：返回反向迭代器。
- `any()` / `all()`：判断是否存在满足条件、是否全部满足条件。
- `next(iterator, default)`：取第一个结果，找不到给默认值。

### 字典与集合

- `setdefault()`：分组时很有用。
- `fromkeys()`：快速按 key 创建字典，也可用于列表去重保序。
- `keys()` / `values()` / `items()`：返回动态视图对象。
- `isdisjoint()`：判断两个集合是否没有交集。

### 标准库

- `collections.Counter`：计数。
- `collections.defaultdict`：自动创建默认容器。
- `copy.deepcopy`：深拷贝嵌套结构。
- `operator.itemgetter`：排序时提取字段。
- `functools.reduce`：累计计算，了解即可，很多场景 `sum()` 或循环更清晰。

## 补充练习具体要求

这一部分对应前面每道题里的“补充练习”。做完主线题后，按编号继续完成这里的要求。

### 第 1 题：变量交换与对象身份

补充目标：理解浅拷贝和深拷贝。

具体要求：

- 创建嵌套列表 `data = [[1, 2], [3, 4]]`。
- 分别生成 `copy1 = data[:]`、`copy2 = copy.copy(data)`、`copy3 = copy.deepcopy(data)`。
- 修改 `data[0].append(99)`。
- 打印 `data`、`copy1`、`copy2`、`copy3`。
- 说明为什么 `copy1` 和 `copy2` 里的内层列表也变了，而 `copy3` 没变。

### 第 2 题：进制转换小工具

补充目标：掌握 `format()` 的进制格式。

具体要求：

- 给 `show_base(n)` 增加一个返回字段 `"no_prefix"`。
- `"no_prefix"` 里包含不带 `0b`、`0o`、`0x` 的二进制、八进制、十六进制。
- 分别用 `format(n, "b")`、`format(n, "o")`、`format(n, "x")` 实现。
- 测试 `10`、`42`、`255` 三个数字。

### 第 3 题：收银小票格式化

补充目标：加入折扣逻辑。

具体要求：

- 计算原始总价 `total`。
- 如果 `total > 100`，折扣价为 `total * 0.9`，否则折扣价等于原价。
- 使用三目运算符生成 `discount_text`，内容为 `"已打9折"` 或 `"无折扣"`。
- 最终打印原价、折扣提示、实付金额。

### 第 4 题：输入解析与类型转换

补充目标：处理脏数据。

具体要求：

- 支持 `" Tom , 18 , 1.75 "` 这类带空格输入。
- 对每个字段使用 `strip()`。
- 如果年龄或身高无法转换，返回 `None`。
- 测试 `"Tom,18,1.75"`、`" Tom , 18 , 1.75 "`、`"Tom,abc,1.75"`、`"Tom,18"`。

### 第 5 题：BMI 等级判断

补充目标：处理非法身高并控制小数位。

具体要求：

- 如果 `height <= 0`，返回 `("invalid", "invalid")`。
- 正常情况下返回 `(round(bmi, 2), level)`。
- 测试 `weight=70, height=1.75`。
- 测试 `height=0` 和 `height=-1`。

### 第 6 题：星期转换器

补充目标：对比 `match case` 和字典查表。

具体要求：

- 保留原来的 `weekday_name(n)`。
- 新增函数 `weekday_name_by_dict(n)`。
- 在新函数中创建字典 `{1: "星期一", ...}`。
- 使用 `days.get(n, "未知")` 返回结果。
- 测试 `1`、`7`、`8`、`0`。

### 第 7 题：猜数字判定器

补充目标：明确返回每次猜测过程。

具体要求：

- 不只返回最终结果，而是返回提示列表。
- 例如 `answer=37, guesses=[10, 50, 37, 40]` 返回 `["too small", "too big", "correct"]`。
- 猜中后必须停止，不处理后面的 `40`。
- 如果没猜中，最后追加 `"not found"`。

### 第 8 题：质数判断

补充目标：减少循环次数，并了解 `any()`。

具体要求：

- 第一版只检查到 `int(n ** 0.5) + 1`。
- 第二版写成 `return not any(n % i == 0 for i in range(...))`。
- 注意 `n < 2` 必须提前返回 `False`。
- 测试 `1`、`2`、`3`、`4`、`17`、`25`。

### 第 9 题：文本菜单循环

补充目标：把菜单拆成函数。

具体要求：

- 写 `add_student()`、`show_students()`、`delete_student()` 三个函数。
- 创建字典 `actions = {"1": add_student, "2": show_students, "3": delete_student}`。
- 用户输入菜单编号后，通过字典找到对应函数并调用。
- 输入 `"0"` 退出。
- 输入其他内容时打印 `"无效选项"`。

### 第 10 题：成绩清洗

补充目标：用列表推导式改写。

具体要求：

- 第一版用普通循环实现。
- 第二版用列表推导式生成清洗后的分数列表。
- 平均分使用 `round(avg, 1)`。
- 空列表时平均分返回 `0`，不要让程序报错。

### 第 11 题：字符串统计器

补充目标：做无大小写单词统计。

具体要求：

- 新增函数 `count_word(text, word)`。
- 使用 `casefold()` 让 `"Python"` 和 `"python"` 视为同一个词。
- 先把 `,`、`.` 替换为空字符串。
- 使用 `split()` 分词。
- 返回目标单词出现次数。

### 第 12 题：文件名批量处理

补充目标：支持不固定长度编号。

具体要求：

- 输入 `"10086_log.txt"` 应输出 `"log"`。
- 先判断文件名是否以 `.txt` 结尾。
- 去掉 `.txt` 后，用 `split("_", 1)` 分成编号和名称。
- 如果没有 `_`，跳过这个文件。
- 编号部分必须全部是数字，可以用 `isdecimal()` 判断。

### 第 13 题：列表去重但保留顺序

补充目标：用字典一行去重。

具体要求：

- 写普通循环版本 `unique_keep_order(items)`。
- 再写 `unique_by_dict(items)`。
- `unique_by_dict(items)` 返回 `list(dict.fromkeys(items))`。
- 测试 `[3, 1, 3, 2, 1, 5]`。
- 对比两个函数的返回结果是否一致。

### 第 14 题：二维列表转置

补充目标：理解 `zip(*matrix)`。

具体要求：

- 第一版用双层循环生成转置结果。
- 第二版使用 `[list(row) for row in zip(*matrix)]`。
- 打印 `list(zip(*matrix))`，观察它返回的是元组。
- 测试 2 行 3 列和 3 行 2 列两个矩阵。

### 第 15 题：按多个条件排序

补充目标：理解排序 key。

具体要求：

- 使用 `sorted(students, key=lambda x: (-x[2], x[1]))`。
- 再尝试用 `operator.itemgetter(2, 1)` 按成绩和年龄升序排序。
- 观察为什么 `itemgetter(2, 1)` 不能直接实现“成绩降序、年龄升序”。
- 最后保留 `lambda` 版本作为正式答案。

### 第 16 题：单词频率统计

补充目标：使用 `Counter`。

具体要求：

- 第一版用普通字典统计。
- 第二版使用 `Counter(words)`。
- 返回结果统一转换为普通字典 `dict(counter)`。
- 测试 `"Python is good, python is simple."`。
- 确认 `"Python"` 和 `"python"` 被统计到同一个 key。

### 第 17 题：两个班共同学生

补充目标：分别用运算符和方法实现集合运算。

具体要求：

- 用 `&` 求交集。
- 用 `-` 求差集。
- 用 `^` 求对称差集。
- 再用 `intersection()`、`difference()`、`symmetric_difference()` 分别实现。
- 比较两组结果是否一致。

### 第 18 题：商品库存合并

补充目标：使用 `defaultdict(int)`。

具体要求：

- 第一版用普通字典和 `get(key, 0)`。
- 第二版创建 `stock = defaultdict(int)`。
- 依次遍历两个库存字典的 `items()`。
- 对相同商品执行累加。
- 最终返回 `dict(stock)`，不要直接返回 `defaultdict`。

### 第 19 题：数据分组

补充目标：同时分组并计算平均分。

具体要求：

- 第一版返回每个班的学生姓名列表。
- 第二版返回每个班的平均分。
- 可以先用字典保存每个班的分数列表，例如 `{"A": [89, 70]}`。
- 最后再计算每个班平均分。
- 用 `round(avg, 1)` 保留 1 位小数。

### 第 20 题：字典视图对象观察

补充目标：区分动态视图和列表快照。

具体要求：

- 创建 `keys_view = d.keys()`。
- 创建 `keys_list = list(d.keys())`。
- 给字典新增 `d["c"] = 3`。
- 分别打印 `keys_view` 和 `keys_list`。
- 说明为什么 `keys_view` 变了，而 `keys_list` 没变。

### 第 21 题：安全求平均值

补充目标：练习文档字符串。

具体要求：

- 给 `safe_average()` 写三引号文档字符串。
- 文档字符串至少说明：函数作用、参数含义、返回值。
- 调用 `help(safe_average)` 查看说明。
- 打印 `safe_average.__doc__`。
- 测试空列表、非空列表、默认值为 `0` 的情况。

### 第 22 题：参数类型练习

补充目标：避免可变默认参数问题。

具体要求：

- `tags` 默认值必须写成 `None`，不要写成 `[]`。
- 在函数内部判断 `if tags is None: tags = []`。
- 测试连续调用两次 `build_profile("Tom", 18)`，确认两个结果里的 `tags` 不是共享的。
- 尝试用 `build_profile(name="Tom", age=18)` 调用，观察 `/` 带来的报错。
- 尝试不用关键字传 `tags`，观察 `*` 带来的报错。

### 第 23 题：不修改原列表

补充目标：理解浅拷贝对嵌套列表不够用。

具体要求：

- 第一版 `add_score()` 使用 `scores.copy()`。
- 测试原列表是否没有变化。
- 创建嵌套列表 `scores = [[80], [90]]`。
- 写一个函数给第一个内层列表追加分数。
- 分别用浅拷贝和 `copy.deepcopy()` 测试，观察原数据是否被影响。

### 第 24 题：函数组合调用

补充目标：让每个函数职责单一。

具体要求：

- `clean_scores(raw_scores)` 只负责清洗，返回整数列表。
- `calc_summary(scores)` 只负责计算，不打印。
- `format_summary(summary)` 只负责把结果变成字符串。
- 主程序里依次调用三个函数。
- 每个函数都写文档字符串。

### 第 25 题：递归展开嵌套列表

补充目标：写清楚递归终止条件。

具体要求：

- 如果当前元素不是列表，直接加入结果。
- 如果当前元素是列表，继续递归展开。
- 测试空列表 `[]`。
- 测试 `[1, [2, []], [3, [4]]]`。
- 在代码注释里写一句：这个递归什么时候停止。

### 第 26 题：lambda 与高阶函数

补充目标：对比高阶函数和推导式。

具体要求：

- 用 `map()` 生成每个商品的小计列表。
- 用 `filter()` 找出小计大于 20 的商品。
- 用 `sorted()` 按小计从高到低排序。
- 再用列表推导式分别实现前两个功能。
- 写一句注释说明你觉得哪种写法更容易读。

### 第 27 题：学生管理小系统

补充目标：补齐边界处理。

具体要求：

- 添加学生前检查 id 是否已存在。
- 删除学生时，如果 id 不存在，返回 `"not found"`。
- 查找学生时使用 `for else`。
- 展示学生时使用 `enumerate(students, start=1)` 输出编号。
- 尝试用 `next((s for s in students if s["id"] == sid), None)` 实现查找函数。

### 第 28 题：文本日志分析器

补充目标：先解析，再统计。

具体要求：

- 写 `parse_log(line)`，返回 `{"date": ..., "level": ..., "user": ..., "action": ...}`。
- 用 `partition("=")` 解析 `user=Tom` 和 `action=login`。
- 写 `parse_logs(logs)`，把所有日志行转换为字典列表。
- 统计函数只接收解析后的列表，不直接处理原始字符串。
- 分别统计级别次数、用户次数、错误用户集合、按日期分组。

### 第 29 题：购物车结算

补充目标：让优惠规则可替换。

具体要求：

- 写默认优惠函数 `default_discount(total)`。
- 如果总价超过 100，返回 `total * 0.9`，否则返回 `total`。
- `checkout(prices, cart, discount_func=default_discount)` 接收优惠函数。
- 商品不存在时加入 `invalid_items`。
- 返回字典中至少包含 `items`、`invalid_items`、`total`、`payable`。

### 第 30 题：简易通讯录

补充目标：标签查询忽略大小写。

具体要求：

- 添加联系人时，`tags` 保存为集合。
- 添加标签时使用 `set.add()`。
- 删除联系人时使用 `contacts.pop(name, None)`。
- 查询标签时，把目标标签和联系人标签都用 `casefold()` 处理。
- 导出通讯录时，遍历 `contacts.items()`，每个联系人输出一行。

## 推荐练习顺序

1. 先完成每道题的主线要求。
2. 再完成本节对应编号的补充要求。
3. 第 1、4、8、14、18、22、27、28、29 题的补充练习最值得优先做。
4. 如果补充练习卡住，先写普通循环版本，再考虑推导式、`lambda` 或标准库版本。
