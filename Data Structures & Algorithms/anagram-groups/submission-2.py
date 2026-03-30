class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] += 1
            res[tuple(count)].append(s)
        return list(res.values())


    def groupAnagramsV1(self, strs: List[str]) -> List[List[str]]:
       # count chars for each string as dict -> T:O(N * M), S:O(N)
       # create a key: [result] O(N * M)
        result = defaultdict(list)
        for s in strs:
            count = {}
            for c in s:
                count[c] = 1 + count.get(c, 0)
            
            # find a way to turn count values to unique key
            key = ""
            count = dict(sorted(count.items()))
            for k, v in count.items():
                key += k + str(v)
            
   
            result[key].append(s)
    
        return list(result.values())

            
