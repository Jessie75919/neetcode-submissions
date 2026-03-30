# Two Heap Pattern, coding by self
class MedianFinder:

    def __init__(self):
        self.large = [] # min-heap
        self.small = [] # max-heap

    def addNum(self, num: int) -> None:

        # inserting
        if self.large and num > self.large[0]:
            heapq.heappush(self.large, num)
        else:
            heapq.heappush(self.small, -num)

        # balacing
        sm_len = len(self.small)
        lg_len = len(self.large)
        if sm_len > lg_len + 1:
            val = -heapq.heappop(self.small)
            heapq.heappush(self.large, val)
        
        if lg_len > sm_len + 1:
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -val)
        
        

    def findMedian(self) -> float:
        sm_len = len(self.small)
        lg_len = len(self.large)

        if sm_len == lg_len:
            return (-self.small[0] + self.large[0]) / 2.0

        if sm_len > lg_len:
            return -self.small[0]
        
        return self.large[0]
        
        