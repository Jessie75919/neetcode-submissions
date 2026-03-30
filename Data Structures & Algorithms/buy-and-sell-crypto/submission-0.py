# brute force
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        _max = 0
        
    
        for i in range(len(prices)):
            base = 0 - prices[i]

            for j in range(i+1, len(prices)):
                
                _max = max(base + prices[j], _max)

        return _max