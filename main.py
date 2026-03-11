# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
import random
#import mytools
#如果要使用其他模块的函数，有两种方法
#方法一，引入模块，写法为import 模块名 ，使用模块名.函数名 import mytools
#方法二，直接引入函数，写法为from 模块名 import 函数名  from mytools import average。对于导入的函数还可以改名，如from mytools import average as avg 


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
#所以养成好喜欢，以后执行代码写在__name__下哦。
# __这个不读做下划线，叫downder __name__也叫做downder name
if __name__ == '__main__':
    student = {
        'name': 'zc',
        'age': 18,
        'height': 1.7
    }
    compy = {
        'appl':23,
        'sumsing':14,
        'huawei':87
    }
    # for i in student.values():
    #     print(i)
    print(student.items())
    a= zip(student.values(),student.keys())
    print(dict(a))
    #print(f'get函数{student.get}')
    # key的作用，选择用什么样的方式来比较
    print(max(compy,key=compy.get))

    # print_hi('PyCharm')
    # class_a_score = [random.randrange(0,100)for _ in range(50)]
    # print(mytools.average(class_a_score))


# See PyCharm help at https://www.jetbrains.com/help/pycharm/
