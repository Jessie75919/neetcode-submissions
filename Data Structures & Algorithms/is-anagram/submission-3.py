class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        # count all chars for 2 strings, if result of count is the same, True, otherwise, False
        # S: O(1), T: O(N)
        sd, td = {}, {}
        for i in range(len(s)):
            sd[s[i]] = 1 + sd.get(s[i], 0)
            td[t[i]] = 1 + td.get(t[i], 0)
 
        return sd == td


        # sort for 2 strings -> 2*O(NlogN)
        # s = sorted(s)
        # t = sorted(t)
        # # 1 forloop for check each char if the same. -> O(N)
        # for i in range(0, len(s)):
        #     if s[i] != t[i]:
        #         return False
        # return True