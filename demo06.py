
print('break语句可以在循环过程中直接退出循环，而continue语句可以提前结束本轮循环，并直接开始下一轮循环。' \
'这两个语句通常都必须配合if语句使用')


# for in 循环
names = ['Michael', 'Bob', 'Tracy']
for name in names:
    print(name)


sum = 0
for x in range(101):
    sum = sum + x 
print('sum:', sum)      


# while 循环
sum = 0
n = 99
while n > 0:
    sum = sum + n
    n = n - 2
print('sum2:', sum)    


# break 语句
n = 1
while n <= 100:
    if n > 10:
        break
    print(n)
    n = n + 1
print('END')    



n = 0
while n < 10:
    n = n + 1
    if n % 2 == 0:
        continue
    print(n)
print('END')