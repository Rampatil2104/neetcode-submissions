class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        lPrice =prices[0]
        for i in range(1,len(prices)):
            profit = max(profit,prices[i]-lPrice)
            if(prices[i]<lPrice):
                lPrice = prices[i]
        return profit
        