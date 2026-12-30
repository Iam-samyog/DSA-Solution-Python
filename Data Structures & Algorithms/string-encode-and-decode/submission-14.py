class Solution:

    def encode(self, strs: List[str]) -> str:
        #Create a String
        # Formula / Algorithm to prcoess this thing will be 
        # length+delimiter+word

        encoded=""
        for e in strs:
            encoded+=str(len(e))+'#'+e
        
        return encoded
    

    def decode(self, s: str) -> List[str]:
        i=0
        decoded=[]
        while i<len(s):
            j=i
            while s[j]!="#":
                j+=1
            length=int(s[i:j])
            word=s[j+1:j+1+length]
            i=1+j+length
            decoded.append(word)
        
        return decoded