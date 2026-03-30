class Solution:

    def encode(self, strs: List[str]) -> str:

        if not strs:
            return ""

        sizes = []
        res = ""
        str_content = ''
        for s in strs:
            sizes.append(str(len(s)))
            str_content += s
        
        for sz in sizes:
            res += str(sz)
            res += ','

        res += '#' + str_content
        
            
        print(res)
        return res

    def decode(self, s: str) -> List[str]:
        if not s:
            return []

        sizes, res, i = [], [], 0
        while s[i] != '#':
            cur = ''
            while s[i] != ',':
                cur += s[i]
                i += 1
            sizes.append(int(cur))
            i += 1
        
        i += 1
        for sz in sizes:
            res.append(s[i:i+sz])
            i += sz
        
        return res
