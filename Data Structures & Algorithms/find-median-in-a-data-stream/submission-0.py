# Brute force approach
class MedianFinder:

    def __init__(self):
        self.nums = []
        

    def addNum(self, num: int) -> None:
        self.nums.append(num)
        

    def findMedian(self) -> float:

        self.nums.sort()
        _len = len(self.nums)
        mid = (0 + _len) // 2
        
        if len(self.nums) % 2 == 1:
            return self.nums[mid]
        
        return (self.nums[mid] + self.nums[mid-1]) / 2


        
        
        