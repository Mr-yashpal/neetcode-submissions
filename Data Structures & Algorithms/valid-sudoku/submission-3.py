class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        sr = [set() for _ in range(9)]
        sc = [set() for _ in range(9)]
        sg = [[set() for _ in range(3)] for _ in range(3)]
        
        for i in range(9):
            for j in range(9):
                if board[i][j] != ".":
                    if board[i][j] in sr[i]:
                        return False
                    sr[i].add(board[i][j])

                if board[j][i] != ".":
                    if board[j][i] in sc[j]:
                        return False
                    sc[j].add(board[j][i])

                if board[i][j] != ".":
                    if board[i][j] in sg[i//3][j//3]:
                        return False
                    sg[i//3][j//3].add(board[i][j])
        
        return True