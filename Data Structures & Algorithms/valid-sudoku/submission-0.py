class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        # check row, col
        for col in range(len(board)):
            r_memo = {}
            c_memo = {}
            for row in range(len(board[0])):
                r_val = board[row][col]
                c_val = board[col][row]
                if r_val != '.':
                    if r_val in r_memo:
                        return False
                    r_memo[r_val] = ''
                if c_val != '.':
                    if c_val in c_memo:
                        return False
                    c_memo[c_val] = ''
        
        
        for square in range(9):
            seen = set()
            for i in range(3):
                for j in range(3):
                    row = (square//3) * 3 + i
                    col = (square % 3) * 3 + j
                    if board[row][col] == '.':
                        continue
                    if board[row][col] in seen:
                        return False
                    seen.add(board[row][col])

        return True

    