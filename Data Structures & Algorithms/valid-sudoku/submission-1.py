class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set)

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == '.':
                    continue
                
                if val in rows[r]:
                    return False
                if val in cols[c]:
                    return False
                if val in squares[(r//3, c//3)]:
                    return False

                cols[c].add(val)
                rows[r].add(val)
                squares[(r//3, c//3)].add(val)
        
        return True

    