from typing import List
nums1 = [1,2,3,0,0,0]
m = 3
nums2 = [2,5,6]
n = 3

#

def merge( nums1: List[int], m: int, nums2: List[int], n: int) -> None:
   i=0
   j=0
   l=0
   #复制下数组1
   nums1_copy = nums1[:m]
   print(nums1_copy)
   while True:
       if nums1_copy[i]<nums2[j]:
           nums1[l]=nums1_copy[i]
           i+=1
       else:
           nums1[l]=nums2[j]
           j+=1
       l+=1
       # if i==m:
       #     while j<n:
       #         nums1[l]=nums2[j]
       #         j+=1
       #         l+=1
       #     break
       # elif j==n:
       #     while i<m:
       #         nums1[l]=nums1_copy[i]
       #         i+=1
       #         l+=1
       #     break
       if i==m or j==n:
           break
   while i<m:
       nums1[l]=nums1_copy[i]
       i+=1
       l+=1
   while j<n:
       nums1[l]=nums2[j]
       j+=1
       l+=1
   print(nums1)
merge(nums1,m,nums2,n)
#print(nums1)
