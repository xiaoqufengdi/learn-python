#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# 字符串和编码
print('包含中文的str')

# 字符串转编码
print('ord(A):', ord('A'))
# 编码转字符串
print('chr(66):', chr(66))
# 16进制
print('\u4e2d\u6587')

print('格式化输出------------------------------------')

# %2d：指定最小宽度为 2，如果只有一位则前面补空格
# %02d：指定最小宽度为 2，如果只有一位则前面补 0
print('%2d-%02d' % (3, 1))
# 3-01 注意3前面有一个空格

# %.2f：格式化一个浮点数， 同时保留 2 位小数，四舍五入，不足2位时补零
print('%.2f' % 3.1415926)
#3.14

str1 = 'Age: %s, Gender: %s' % (25, True)
print(str1)

# 用%%来表示一个%
str2 = 'growth rate: %d %%' % 7
print(str2)

# format()方法，它会用传入的参数依次替换字符串内的占位符{0}、{1} 表示索引位置，  .1f表示保留一位小数
str3 = 'Hello, {0}, 成绩提升了 {1:.1f}%'.format('小明', 17.125)
print(str3)


#f开头的字符串，称之为f-string，它和普通字符串不同之处在于，字符串如果包含{xxx}，就会以对应的变量替换
r = 2.5
s = 3.14 * r ** 2
print(f'The area of a circle with radius {r} is {s:.2f}')


s1 = 72
s2 = 85
r = 100*(85 - 72)/72
print('%.1f%%' % r)