class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        count1 = defaultdict(int)
        for c in s1:
            count1[c] += 1

        need = len(count1)
        
        for i in range(len(s2)):
            count2, cur = defaultdict(int), 0

            for j in range(i, len(s2)):
                c = s2[j]    
                count2[c] += 1

                fre_count1 = count1.get(c, 0)

                if fre_count1 < count2[c]:
                    break
                if fre_count1 == count2[c]:
                    cur += 1
                if cur == need:
                    return True
        
        return False
