class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
       # count chars for each string as dict -> T:O(N * max(str)), S:O(N)
       # create a key: [result] O(N)

        result = {}
        for s in strs:
            count = {}
            for c in s:
                count[c] = 1 + count.get(c, 0)
            
            key = ""
            count = dict(sorted(count.items()))
            for k, v in count.items():
                key += k + str(v)
            print(key)
            if key in result:
                result[key].append(s)
            else:
                result[key] = [s]
    

        return list(result.values())

            
