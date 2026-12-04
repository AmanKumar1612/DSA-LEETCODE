class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_p=prices[0]
        profit=0
        for i in prices:
            d = i -  min_p
            if d > profit:
                profit=d
                
            if i < min_p:
                
                min_p = i
        return profit