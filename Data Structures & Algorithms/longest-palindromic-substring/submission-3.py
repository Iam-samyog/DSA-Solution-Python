class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        
        #Every palindrom  has one of two centers
        # Odd length-> single character center
        # even length -> between two characters

        #Instead of checking all the substrings
        # Treat every index as a possible center
        # Expand left and right while characters amtch

        result_len=0
        result_index=0

        for i in range(len(s)):
            #Odd length
            l,r=i,i
            while l>=0 and r<len(s) and s[l]==s[r]:
                if r-l+1>result_len:
                    result_index=l
                    result_len=r-l+1
                l-=1
                r+=1
            
            #Odd length
            l,r=i,i+1
            while l>=0 and r<len(s) and s[l]==s[r]:
                if r-l+1>result_len:
                    result_index=l
                    result_len=r-l+1
                l-=1
                r+=1
        
        return s[result_index:result_len+result_index]



