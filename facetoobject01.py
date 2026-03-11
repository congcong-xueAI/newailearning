'''
对象：对象是可以接收消息的实体，面向对象编程就是通过给对象发消息达到解决问题的目的
对象 = 数据+函数 合并为一个整体
类，把一大类对象的共同特征（静态与动态特征），抽取出来后的得到的一个抽象概念。
类是对象的蓝图，有了类才能创造对象
面向对象编程：
1、定义类
    ~数据抽象：找到与对象相关的静态特征（属性）
    ~行为抽象：找到与对象相关的动态特征（方法）
2、造对象
3、发消息
类的命名，驼峰命名法
'''


class Student:
    # __init__这个方法的名字是不能改的。self代表学生对象。Student对象初始化时，赋予name与age。数据抽象的过程
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # 行为抽象
    def eat(self):
        print(f'{self.name}正在吃饭')

    def study(self, course_name):
        print(f'{self.name}正在学习{course_name}课程')

    def play(self, gamename):
        print(f'{self.name}正在玩{gamename}游戏')

    def watch_tv(self):
        if self.age < 18:
            print(f'{self.name}未满18岁，观看内容受限')
        else:
            print(f'{self.name}大于18岁，随便看任何内容')
#创建对象，类名（参数1，参数2） self不用传
stu1 = Student('王大翠',23)
sut2 = Student('小明',22)
stu1.study('AI大模型应用开发')
sut2.study('dify开发')