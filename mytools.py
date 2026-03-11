import random


def average(numbers):
    total = 0
    for number in numbers:
        total += number
    return total / len(numbers)

#如果直接这样写，其他模块调用本模块中的函数时，也会执行以下的代码，如果不想执行，
# 则需要将代码放在if __name__ == '__main__':中
numbers = [random.randrange(1,10)for _ in range(20)]
print(numbers)

#所以养成好喜欢，以后执行代码写在__name__下哦。
# __这个不读做下划线，叫downder __name__也叫做downder name
#如果直接运行mytools.py，则__name__的值为__main__
#如果在其他模块中引入本模块，则__name__的值为mytools，mytools不等于__main__，所以在其他模块中，这段代码不会执行
if __name__ == '__main__':
    numbers1 = [random.randrange(20,100)for _ in range(20)]
    print(numbers1)