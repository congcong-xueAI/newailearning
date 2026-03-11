arraylist = [23,54,12,45,12,44,23,78]

def paixumaopa(arr):
    for i in  range(1,len(arr)):
        swap = False
        for j in range(0,len(arr)-i):  #每次这一层全部遍历完成后最大的值已经在最后面了，所以可以缩减尾部索引
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
                swap = True
        if not swap:  #如果二层循环时没有发生两两交换，说明已经排好了，可以节省计算资源
            break


def fanpaixumaopao(arr):
    for i in range(1,len(arr)):
        swap = False
        for j in range(0, len(arr) - i):  # 每次这一层全部遍历完成后最大的值已经在最后面了，所以可以缩减尾部索引
            if arr[j] < arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swap = True
        if not swap:
            break

paixumaopa(arraylist)
print(arraylist)

fanpaixumaopao(arraylist)
print(arraylist)