class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        start = 0
        maxProfit = 0
        for end in range(len(prices)):
            while prices[start] > prices[end]:
                start += 1
            maxProfit = max(maxProfit, prices[end] - prices[start])
        
        return maxProfit