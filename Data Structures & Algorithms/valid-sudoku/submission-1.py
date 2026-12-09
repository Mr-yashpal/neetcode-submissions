class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        sr = set()        
        sc = set()        

        for j in range(9):
            sr.clear()
            sc.clear()
            for i in range(9):
                if board[i][j] != ".":
                    if board[i][j] in sr:
                        print(f"{board[i][j]=}")
                        return False
                    sr.add(board[i][j])

                if board[j][i] != ".":
                    if board[j][i] in sc:
                        print(f"{board[j][i]=}")
                        return False
                    sc.add(board[j][i])
 
        for ci in range(0, 9, 3):
            for rj in range(0, 9, 3):        
                sc.clear()
                for i in range(ci, ci + 3):
                    for j in range(rj, rj + 3):
                        if board[i][j] == ".":
                            continue
                        if board[i][j] in sc:
                            print(f"{board[i][j]=}")
                            return False
                        sc.add(board[i][j])
            
        return True