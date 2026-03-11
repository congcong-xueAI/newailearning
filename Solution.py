from typing import List

class Solution:
    def sortByBits(self, arr: List[int]) -> List[int]:
        arr.sort()
        for i in range(len(arr)):
            arrchangei = bin(arr[i])[2:]
            for j in range(i + 1, len(arr)):
                arrchangej = bin(arr[j])[2:]
                if self.countone(arrchangei) > self.countone(arrchangej):
                    arr[i], arr[j] = arr[j], arr[i]
        return arr

    # 定义一个数二进制数中1的个数的函数
    def countone(self, num) -> int:
        count = 0
        for i in num:
            if i == "1":
                count += 1
        return count

# 测试代码
if __name__ == "__main__":
    test = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    solution = Solution()
    result = solution.sortByBits(test)
    print(result)
    # 先做一次从小到大的排序后，转二进制
    # 遍历并统计1的数量，从索引i=0开始，如果i中1的数量大于i+1,则交换位置。冒泡排序
    # 不用考虑相等1的排序，因为已经是从大到小排了
