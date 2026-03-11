import random

a = [True]*30
#print(a)
index,number,count =0,0,0
while count<15:
    if a[index]:
        number+=1
        if number==9:
            a[index]=False
            number=0
            count+=1
    index+=1
    if index==30:
        index =0
    #计数9个


for person in a:
    print('女' if person else '男',end=' ')  #三元运算符
print()
print('=='*20)
#还有一种精简算法
persons = [i for i in range(1,31)]
for _ in range(15):
    persons = persons[9:]+persons[:8]
for i in range(1,31):
    print('女' if i in persons else '男',end=' ')
print()

def yaoshaizi(count):
    """
    这是一个摇色子的函数

    :param count: 摇了几次
    :return:几次累加的结果
    """
    total = 0
    for _ in range(count):
        num = random.randrange(1,7)
        total = total+num
    return total

b = 4
print(yaoshaizi(b))
