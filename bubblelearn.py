def bubble_sort(nums:list,fuc=lambda x,y:x>y,ascend=True)->list:
    nums = nums.copy()
    for i in range(1,len(nums)):
        mark = True
        for j in range(0,len(nums)-i):
            if fuc(nums[j],nums[j+1]):
                nums[j],nums[j+1] = nums[j+1],nums[j]
                mark = False
        if mark:
            break
    if not ascend:
        nums = nums[::,-1]
    return nums