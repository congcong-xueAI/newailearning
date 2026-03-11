import numpy as np
a = np.arange(12).reshape(3,4)
print(a)
b = np.copy(a)
c = a.view()
# print(b)
# print(c)
# c[1,1]=13
# print(a)
# print(c)
# print(b)
data = np.sin(np.arange(20)).reshape(5,4)
ind = data.argmax(axis=0)
print(f'data的值为{data}')
print(f'ind的值是按data的列取最大值的列坐标{ind}')
data_max = data[ind,np.arange(data.shape[1])]
print(data_max)

aa = np.arange(0,40,10)
print(aa)
print(aa.shape)
bb = np.tile(aa,(4,2))
print(bb.shape)
print(bb)


