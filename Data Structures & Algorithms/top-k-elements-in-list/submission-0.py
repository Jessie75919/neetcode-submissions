class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # for loop 1 time for generating countDict: {'num': count}
        count = {}

        for num in nums:
            key = str(num)
            count[key] = 1 + count.get(key, 0)
        
        # sort countDict by count
        sorted_dict = dict(sorted(count.items(), key=lambda item: item[1], reverse=True))

        print()
        res = []
        i = 0
        for key, v in sorted_dict.items():
            if i < k:
                res.append(int(key))
                i += 1
        
        return res

         
