# list 和 tuple
classmates = ['Michael', 'Bob', 'Tracy']
print(classmates)

len(classmates)

classmates.append('Adam')
classmates.insert(1, 'Lucy')
classmates.pop()
# 空数组
L = []


# tuple 元组 tuple和list非常类似，但是tuple一旦初始化就不能修改
# 因为tuple不可变，所以代码更安全。如果可能，能用tuple代替list就尽量用tuple
classmates2 = ('Michael', 'Bob', 'Tracy')
print(classmates2)
# 空的tuple
t = ()
# 只有一个元素的tuple，必须加逗号
t2 = (1,)

L2 = [
    ['Apple', 'Google', 'Microsoft'],
    ['Java', 'Python', 'Ruby', 'PHP'],
    ['Adam', 'Bart', 'Bob']
]

print(L2[0][0])
print(L2[1][1])
print(L2[2][2])