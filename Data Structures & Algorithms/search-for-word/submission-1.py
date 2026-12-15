class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        


        #To calculate the length of the board
        ROWS,COLS=len(board),len(board[0])
        # A data structure to prevent duplicates
        


        #Depth for search; Backtracking, (r,c,i) -> i-> word 
        def dfs(r,c,i):
            #If I have found the word probably I will return True
            if i==len(word):
                return True
            
            #Edge case that we are writing to prevent if the word is not that 
            if (r<0 or c<0 or (r>=ROWS) or c>=COLS or word[i]!=board[r][c]):
                return False
            
            path=board[r][c]
            board[r][c]="#"
            res=(dfs(r+1,c,i+1) or dfs(r-1,c,i+1) or dfs(r,c+1,i+1) or dfs(r,c-1,i+1))
            board[r][c]=path
            return res
        
        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r,c,0):
                    return True
        
        return False