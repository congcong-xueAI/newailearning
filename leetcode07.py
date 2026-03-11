from typing import List


def maxProfit(prices: List[int]) -> int:
    max = 0
    n = len(prices)
    for i in range(n-1):
        for j in range(i,n):
            profit = prices[j]-prices[i]
            if profit>max:
                max = profit
    if max>0:
        return max
    else:
        return 0
prices = [7,1,5,3,6,4]

a= maxProfit(prices)
print(a)