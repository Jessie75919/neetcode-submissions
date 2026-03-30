# Two Heap Pattern
class MedianFinder:

    def __init__(self):
        self.small = [] # max-heap
        self.large = [] # min-heap
    
    def _to_small(self, val):
        heapq.heappush(self.small, val * -1)

    def _pop_small(self):
        return heapq.heappop(self.small) * -1
    
    def _to_large(self, val):
        heapq.heappush(self.large, val)
    
    def _pop_large(self):
        return heapq.heappop(self.large)
    
    def addNum(self, num: int) -> None:
        if self.large and num > self.large[0]:
            self._to_large(num)
        else:
            self._to_small(num)

        if len(self.small) > len(self.large) + 1:
            val = self._pop_small()
            self._to_large(val)

        if len(self.large) > len(self.small) + 1:
            val = self._pop_large()
            self._to_small(val)

        
    def findMedian(self) -> float:
        
        _len_small = len(self.small)
        _len_large = len(self.large)

        if _len_small == _len_large:
            return (-self.small[0] + self.large[0]) / 2.0

        if _len_small > _len_large:
            return -self.small[0]
        
        return self.large[0]

        