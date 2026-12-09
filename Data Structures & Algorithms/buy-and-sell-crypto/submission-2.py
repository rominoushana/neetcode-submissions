class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # profit = (prices[sell] - prices[buy])
        # only bought one day so no profit.
        if len(prices) < 2:
            return 0
            
        maxProfit = 0 
        minPrice = prices[0]
        
        for currentDay in range(1, len(prices)):
            currentPrice = prices[currentDay]
            profit = currentPrice - minPrice
            minPrice = min(minPrice, currentPrice)
            maxProfit = max(maxProfit, profit)
        
        return maxProfit


        