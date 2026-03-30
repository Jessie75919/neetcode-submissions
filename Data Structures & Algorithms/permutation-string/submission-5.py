class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        if len(s1) > len(s2):
            return False

        count_1 = [0] * 26
        count_2 = [0] * 26

        for i in range(len(s1)):

            count_1[ord(s1[i]) - ord('a')] += 1
            count_2[ord(s2[i]) - ord('a')] += 1

        match = 0
        for i in range(26):
            if count_1[i] == count_2[i]:
                match += 1
        
        need = len(count_1)
        
        l = 0
        
        for r in range(len(s1), len(s2)):
            if match == 26:
                return True

            
            idx = ord(s2[r]) - ord('a')
            count_2[idx] += 1
            if count_1[idx] == count_2[idx]:
                match += 1
            elif count_1[idx] + 1 == count_2[idx]:
                match -= 1

            idx = ord(s2[l]) - ord('a')
        
            count_2[idx] -= 1
            if count_1[idx] == count_2[idx]:
                match += 1
            elif count_1[idx] - 1 == count_2[idx]:
                match -= 1
            
            l += 1

        return match == 26



            







            
