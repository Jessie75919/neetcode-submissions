class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # heapq.push((freq, num))
        count = defaultdict(int)
        for n in nums:
            count[str(n)] += 1

        q = []
        for n, freq in count.items():
            heapq.heappush(q, (-freq, int(n)))

        res = []
        for i in range(0, k):
            res.append(heapq.heappop(q)[1])

        return res