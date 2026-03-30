class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        productAll = 1
        zeroCount = 0
        for n in nums:
            if n == 0:
                zeroCount += 1
            if n != 0:
                productAll *= n

        if zeroCount > 1:
            return [0] * len(nums)
        
        res = []
        for n in nums:
            if zeroCount:
                if n != 0:
                    res.append(0)
                else:
                    res.append(int(productAll)) 
                continue
            
            res.append(int(productAll/n))

        return res