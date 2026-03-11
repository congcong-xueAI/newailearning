a = 100
b = bin(a)
count = 0
for i,num in enumerate(b[2:],start=2):
    if num=="1":
        count+=1
        print(f"当前count值{count}")




"""
arraylist = [10,22,12,543,66,123,456]
for i,num1 in enumerate(arraylist[1:],start=1):
    print(f"i的值{i}num1的值{num1}")"""
