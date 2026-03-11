from typing import List


def majorityElement(nums: List[int]) -> int:
    dict = {}
    for num in nums:
        if num in dict:
            dict.update({num: dict.get(num, 0) + 1})
        else:
            dict.update({num: 1})
    for key,value in dict.items():
        if value>len(nums)//2:
            return key
    return 0

nums1 = [3,2,3]
nums2 = [2,2,1,1,1,2,2]
print(majorityElement(nums1))
print(majorityElement(nums2))

