from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:



        count = defaultdict(list)

        for s in strs:
            score = self.count_to_score(s)
            if len(count[score]) == 0:
                count[score] = []
            count[score].append(s)

        return list(count.values())



    def count_to_score(slef, s):
        if s == "":
            return s

        store = [0] * 26
        score = ""
        for c in s:
            store[ord(c) - 97] += 1
        
        for i in range(0, 26):
            c = chr(i + 97)
            score += c + str(store[i])

        return score

        