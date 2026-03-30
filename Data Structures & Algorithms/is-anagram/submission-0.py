class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        # count all chars for 2 strings, if result of count is the same, True, otherwise, False
        # S: O(N), T: O(N)
        # sd = dict()
        # for c in s:
        #     if c in sd:
        #         sd[c] += 1
        #     else:
        #         sd[c] = 1

        # td = dict()
        # for c in t:
        #     if c in td:
        #         td[c] += 1
        #     else:
        #         td[c] = 1

        # for k in sd:
        #     if k not in td:
        #         return False
        #     if sd[k] != td[k]:
        #         return False
        
        # return True


        # sort for 2 strings -> 2*O(NlogN)
        s = sorted(s)
        t = sorted(t)
        # 1 forloop for check each char if the same. -> O(N)
        for i in range(0, len(s)):
            if s[i] != t[i]:
                return False
        return True