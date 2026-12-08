class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        s = set()        
        for c in board:
            s.clear()
            for r in c:
                if r == ".":
                    continue
                if r in s:
                    print(f"{r=}")
                    return False
                s.add(r)

        for j in range(9):
            s.clear()
            for i in range(9):
                if board[i][j] == ".":
                    continue
                if board[i][j] in s:
                    print(f"{board[i][j]=}")
                    return False
                s.add(board[i][j])
 
        for ci in range(0, 9, 3):
            for rj in range(0, 9, 3):        
                s.clear()
                for i in range(ci, ci + 3):
                    for j in range(rj, rj + 3):
                        if board[i][j] == ".":
                            continue
                        if board[i][j] in s:
                            print(f"{board[i][j]=}")
                            return False
                        s.add(board[i][j])
            
        return True