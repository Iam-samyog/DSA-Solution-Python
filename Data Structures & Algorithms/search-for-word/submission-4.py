class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        

        # Time Complexity is. 0(M X N X 3^L) Where L is the height of the Tree 
        
        # Space Complexity is 0(L) where L is the legnth of the word
        # First define the length
        ROWS,COLS=len(board),len(board[0])
        # seen=set() # We don't need this data Strucutre

        def dfs(r,c,i):
            if i==len(word):
                return True
            
            #Write down the edge cases in which we check if the word is correct or not, if we have visited it already or not, if we moved beyond the length of the ROWS and COLS
            if r<0 or c<0 or r>=ROWS or c>=COLS or  word[i]!=board[r][c]:
                return False
            
            path=board[r][c]
            board[r][c]="#"
            #Left, right and up and down
            found=dfs(r+1,c,i+1) or dfs(r-1,c,i+1) or dfs(r,c-1,i+1) or dfs(r,c+1,i+1)
            board[r][c]=path
            return found
        
        #0(ROWS X COLS)
        #ROWS:M
        #COLS: N 
        # 0(MN)
        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r,c,0):
                    return True
        
        return False
            