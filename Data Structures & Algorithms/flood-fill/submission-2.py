class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        """
        1 1 1
        1 1 0
        1 0 1
        """


        def dfs(r, c, targetColor):
            
            if not (0 <= r < len(image) and 0 <= c < len(image[0])):
                return

            if image[r][c] != targetColor or image[r][c] == color:
                return 

            print(r, c, image[r][c])
            image[r][c] = color

            dfs(r-1, c, targetColor)
            dfs(r+1, c, targetColor)
            dfs(r, c-1, targetColor)
            dfs(r, c+1, targetColor)

        
        dfs(sr, sc, image[sr][sc])
        return image
