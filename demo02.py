#  python 基础

# 斜杠转义
print('\\\n\\')
# r后面不转义
print(r'\\\t\\')
print('布尔值--------------------')
print(True and False)
print(True or False)
print(not True)

age = 19
if age >=18:
    print('adult')
else:
    print('teenager')    

# 空值 None  None不能理解为0，因为0是有意义的，而None是一个特殊的空值

# 变量
print('变量----------------------字母、数字、下划线且不能与数字开头要求同js')
aa = 11

a = 123 # a是整数
print(a)
a = 'ABC' # a变为字符串
print(a)
# 这种变量本身类型不固定的语言称之为动态语言
b = a;
a= 'xyz'
print(b, a)

print('除法-------------------------------------------------------------')
print(10/3)
# 即使恰好整除，结果也是浮点数
print(9/3) 
# 地板除
print(10//3)
# 3 取整



n = 123
f = 456.789
s1 = 'Hello, world'
s2 = 'Hello, \'Adam\''
s3 = r'Hello, "Bart"'
s4 = r'''Hello,
Bob!'''

print(n, f, s1, s2, s3, s4)





