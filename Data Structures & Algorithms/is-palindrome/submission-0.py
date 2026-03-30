class Solution:
    def isPalindrome(self, s: str) -> bool:
        

        mapping = {}
        for i in range(0, 10):
            mapping[str(i)] = str(i)
        
        for i in range(65, 91):
            ch = chr(i)
            mapping[ch] = ch.lower()

        for i in range(97, 123):
            ch = chr(i)
            mapping[ch] = ch 

        
        start, end = 0, len(s) - 1
        while start <= end:
            st_ch = mapping.get(s[start], None)
            
            if st_ch is None:
                start += 1
                continue
            end_ch = mapping.get(s[end], None)
            
            if end_ch is None:
                end -= 1
                continue

            if st_ch != end_ch:
                return False
            start += 1
            end -= 1

        return True

    def should_check(self, s):
        _id = id(s)
        return 65 <= _id <= 90 or 48 <= _id <= 57 or 97 <= _id <= 122



        