# 条件判断
age = 20
if age >= 18:
    print('your age is', age)
    print('adult')
elif age >= 6:
    print('your age is', age)
    print('teenager')    
else: 
    print('kid')


s = input('birth: ')
birth = int(s)
if birth < 2000:
    print('00前')
else:
    print('00后')   


print('------------------------------------------')
height = 1.75
weight = 80.5

bmi = weight / height ** 2
if bmi < 18.5:
    print('过轻')
elif bmi < 25:
    print('正常')
elif bmi < 28:
    print('过重')
elif bmi < 32:
    print('肥胖')
else:
    print('严重肥胖')

# if 嵌套
age = 20
is_student = True

if age >= 18:
    print('Adult')
    # 这里可以嵌套新的 if
    if is_student:
        print('You are a student adult.')
    else:
        print('You are a working adult.')
elif age >= 6:
    print('Teenager')
else:
    print('Kid')

score = 'B'

match score:
    case 'A':
        print('优秀')
    case 'B':
        print('良好')
    case 'C':
        print('及格')
    case 'D':
        print('不及格')
    # 表示匹配到其他任何情况    
    case _:
        print('bad grade')


# match
age = 15
match age:
    # ✅ 正确：先匹配任意值赋给 x，再检查 x < 10 是否为真
    case x if x< 10:
        # 类似于js的模板字符串
        print(f'< 10 years old: {x}')
    case 10:
        print('10 years old.')
    case 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18:
        print('11~18 years old.')
    case 19:
        print('19 years old.')
    case _:
        print('not sure.')



'-'.join(['a', 'b', 'c']) 
# "a-b-c"


args = ['gcc', 'hello.c', 'world.c', 'my.c']
# args = ['clean']
# args = ['gcc']

match args:
    # 如果仅出现gcc，报错:
    case ['gcc']:
        print('gcc: missing source file(s).')
    # 出现gcc，且至少指定了一个文件:
    case ['gcc', file1, *files]:
        print('gcc compile: ' + file1 + ', ' + ', '.join(files))
    # 仅出现clean:
    case ['clean']:
        print('clean')
    case _:
        print('invalid command.')
