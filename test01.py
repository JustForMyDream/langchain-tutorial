# print("Hello World!")   
# print(type(10))



# def say_hello(name):
#     print("Hello, " + name + "!")
    

# 列表的特点
# 1. 列表是有序的
# 2. 列表是可变的
# 3. 列表可以存储不同类型的元素
# 4. 列表可以嵌套其他列表   
# my_list = [1, 2, 3, 4, 5]
# print(my_list)
# print(type(my_list))

# #列表操作
# print(my_list[0])
# print(my_list[1:3])
# print(my_list[1:])
# print(my_list[:3])
# print(my_list[::2])

# my_list = [1, 2, 3, 4, 5]
# #列表遍历
# for item in my_list:
#     print(item)

# while True:
#     item = my_list.pop()
#     print(item)
#     if not my_list:
#         break

#元祖特点：
# 1. 元祖是有序的
# 2. 元祖是不可变的
# 3. 元祖可以存储不同类型的元素 
# my_tuple = (1, 2, 3, 4, 5)
# print(my_tuple)
# print(type(my_tuple))

#集合的特点
# 1. 集合是无序的
# 2. 集合是可变的
# 3. 集合可以存储不同类型的元素
# 4. 集合不可以嵌套其他集合
# 5. 集合可以进行交集、并集、差集等操作
# 6. 集合可以进行添加、删除、清空等操作
# 7. 集合能否重复元素：否
my_set = {1, 2, 3, 4, 5}
print(my_set)
print(type(my_set))

#集合的操作
# 1. 交集
print(my_set & {2, 3, 4, 5})
# 2. 并集
print(my_set | {2, 3, 4, 5})
# 3. 差集
print(my_set - {2, 3, 4, 5})
# 4. 对称差集
print(my_set ^ {2, 3, 4, 5})


#字典的定义
# 1. 字典是无序的
# 2. 字典是可变的
# 3. 字典可以存储不同类型的元素
# 4. 字典的键必须是不可变的
# 5. 字典的键不能重复
# 6. 字典可以进行添加、删除、清空等操作
# 7. 字典能否重复元素：否
my_dict = {"name": "张三", "age": 18, "gender": "男"}
print(my_dict)
print(type(my_dict))

#字典的操作
# 1. 访问字典元素
print(my_dict["name"])
print(my_dict.get("age"))
# 2. 修改字典元素
my_dict["age"] = 20
print(my_dict)
# 3. 添加字典元素
my_dict["address"] = "中国"
print(my_dict)
# 4. 删除字典元素
del my_dict["gender"]
print(my_dict)
# 5. 清空字典元素
my_dict.clear()
print(my_dict)


##文件操作
# 1. 打开文件
file = open("test.txt", "w")
# 2. 写入文件
file.write("Hello, World!")
# 3. 关闭文件
file.close()
