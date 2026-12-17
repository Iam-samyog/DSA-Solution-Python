class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        #Valid Palindrome or not?
        #Brute Force approach or Two pointer

        #Two loops
        res=[]
        for x in s:
            if x.isalnum():
                a=x.lower()
                res.append(a)
        
        return res==res[::-1]

