class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # heapq.push((freq, num))
        count = defaultdict(int)
        for n in nums:
            count[n] += 1

        heap = []
        for n, freq in count.items():
            heapq.heappush(heap, (freq, n))
            if len(heap) > k:
                heapq.heappop(heap)

        res = []
        for i in range(0, k):
            res.append(heapq.heappop(heap)[1])

        return res