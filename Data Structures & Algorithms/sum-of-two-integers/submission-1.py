class Solution:
    def getSum(self, a: int, b: int) -> int:
        #
        #XOR and the & to solve this problem
        MASK = 0xFFFFFFFF
        MAX_INT = 0x7FFFFFFF
        while b&MASK !=0:
            carry=((a&b)<<1 ) & MASK
            a=(a^b) &MASK
            b=carry
        
        return a if a<=MAX_INT else ~(a^MASK)

        