class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        # First define the length
        ROWS,COLS=len(board),len(board[0])
        seen=set()

        def dfs(r,c,i):
            if i==len(word):
                return True
            
            #Write down the edge cases in which we check if the word is correct or not, if we have visited it already or not, if we moved beyond the length of the ROWS and COLS
            if r<0 or c<0 or r>=ROWS or c>=COLS or (r,c) in seen or word[i]!=board[r][c]:
                return False
            
            seen.add((r,c))
            #Left, right and up and down
            found=dfs(r+1,c,i+1) or dfs(r-1,c,i+1) or dfs(r,c-1,i+1) or dfs(r,c+1,i+1)
            seen.remove((r,c))

            return found
        

        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r,c,0):
                    return True
        
        return False
            