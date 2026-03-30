class Solution:

    """
    使用 '長度:字串內容' 的格式進行編碼和解碼。
    例如：["neet", "code"] -> "4:neet4:code"
    """

    def encode(self, strs: List[str]) -> str:
        """
        將字串列表編碼為單一字串。
        
        Args:
            strs: 要編碼的字串列表。
            
        Returns:
            編碼後的單一字串。
        """
        if not strs:
            return ""
        
        encoded_string = []
        for s in strs:
            # 格式： str(len(s)) + ":" + s
            # 將長度和內容用固定的分隔符連接
            encoded_string.append(f"{len(s)}:{s}")
            
        return "".join(encoded_string)

    def decode(self, s: str) -> List[str]:
        """
        將編碼字串解碼回原始字串列表。
        
        Args:
            s: 編碼後的單一字串。
            
        Returns:
            原始字串列表。
        """
        if not s:
            return []
        
        decoded_strs = []
        i = 0
        n = len(s)
        
        while i < n:
            # 1. 找到分隔符 ':' 的位置
            delimiter_index = s.find(':', i)
            
            # 如果找不到分隔符，表示編碼格式錯誤或已到達字串末尾
            if delimiter_index == -1:
                # 為了安全起見，如果字串結束而沒有解析完，應拋出錯誤，但這裡假設輸入總是有效的編碼
                break

            # 2. 提取長度資訊
            length_str = s[i:delimiter_index]
            try:
                length = int(length_str)
            except ValueError:
                # 處理長度部分不是有效數字的情況，表示編碼格式錯誤
                # 實際工程中應拋出異常
                return [] 

            # 3. 計算內容的起始和結束索引
            content_start = delimiter_index + 1
            content_end = content_start + length
            
            # 確保內容長度沒有超出總字串範圍
            if content_end > n:
                # 編碼不完整或錯誤
                return [] 

            # 4. 提取字串內容
            content = s[content_start:content_end]
            decoded_strs.append(content)

            # 5. 更新索引 i 到下一個字串的長度資訊開頭
            i = content_end
            
        return decoded_strs
