class Solution:
    def reverseBits(self, n: int) -> int:
        #Reverse bits
        res=0
        for i in range(32):
            #Two ideas over here
            bits=n&1
            res= res<<1|bits
            n >>=1
        return res