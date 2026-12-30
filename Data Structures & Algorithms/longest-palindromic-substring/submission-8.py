class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        
        result_len=0
        result_index=0
        for i in range(len(s)):
            #Odd length
            l,r=i,i
            while l>=0 and r<len(s) and s[l]==s[r]:
                if r-l+1>result_len:
                    result_len=r-l+1
                    result_index=l
                l-=1
                r+=1

            l,r=i,i+1
            while l>=0 and r<len(s) and s[l]==s[r]:
                if r-l+1>result_len:
                    result_len=r-l+1
                    result_index=l
                l-=1
                r+=1
        
        return s[result_index:result_index+result_len]
            


            