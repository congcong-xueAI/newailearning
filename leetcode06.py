from typing import List

nums = [1,2,3,4,5,6,7]
a=nums[-7]
for i in range(-1,-7,-1):
    print(i)
def rotate(nums: List[int], k: int) -> None:
    nums_copy = nums.copy()
    lenth = len(nums_copy)
    k = k%lenth ## 处理 k 大于数组长度的情况
    for i in range(lenth):
        nums[(i + k) % lenth] = nums_copy[i]

