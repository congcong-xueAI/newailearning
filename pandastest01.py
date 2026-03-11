import pandas as pd
data=pd.read_csv("C:\\Users\\sunzc\\Desktop\\memory_training.csv",encoding='gbk')
print(data.head())
print('=============================')
#所以loc(行选择器，列选择器)
print(data.loc[[0,2],['日期','训练类型']])

a = data.loc[: ,['时长(分钟)']]
b = data.loc[:,['时长(分钟)']]
print(a+b)
print(a*b)