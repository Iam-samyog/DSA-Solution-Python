class Solution:
    def isValid(self, s: str) -> bool:
        
        hashmap={
            "]":'[',
            "}":"{",
            ')':'('
        }
        stack=[]
        for x in s:
            if x in hashmap:
                if stack and stack[-1]==hashmap[x]:
                    stack.pop()
                else:
                    return False
            
            else:
                stack.append(x)
        
        return True if not stack else False