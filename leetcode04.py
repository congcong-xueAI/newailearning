# 给你一个有序数组 nums ，请你 原地 删除重复出现的元素，使得出现次数超过两次的元素只出现两次 ，返回删除后数组的新长度。
# 不要使用额外的数组空间，你必须在 原地 修改输入数组 并在使用 O(1) 额外空间的条件下完成。
from typing import List

nums = [1,1,1,2,2,3]
def removeDuplicates(nums: List[int]) -> int:
    point = len(nums)-1
    if point <=1:
        return len(nums)
    while point >=2:
        if nums[point]==nums[point-1]&nums[point]==nums[point-2]:
            nums.pop(point)
        point-=1
    return len(nums)
longer = removeDuplicates(nums)
print(longer)
print(nums)