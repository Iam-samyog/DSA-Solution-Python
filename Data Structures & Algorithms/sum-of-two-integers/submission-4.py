class Solution:
    def getSum(self, a: int, b: int) -> int:
        #
        #XOR and the & to solve this problem
        # MASK = 0xFFFFFFFF
        # MAX_INT = 0x7FFFFFFF
        # while b&MASK !=0:
        #     carry=((a&b)<<1 ) & MASK
        #     a=(a^b) &MASK
        #     b=carry
        
        # return a if a<=MAX_INT else ~(a^MASK)

        #inorder to understand
        # do the & and get the rightmost bit
        # Make the room for the new one by using left shift << and add it using |. add the rightmost bit
        #do the left shiff of the word

        #I want to add tow numbers
        # And and & are the same 
        #Carry and the add
        # Add is similar to XOR operation and carry is similar to AND operation
        MASK=0xFFFFFFFF
        MAX_INT=0x7FFFFFFF
        while b&MASK:
            carry=((a&b) << 1) & MASK
            a=(a^b) & MASK
            b=carry
        return a if a<=MAX_INT else ~(a^MASK)
