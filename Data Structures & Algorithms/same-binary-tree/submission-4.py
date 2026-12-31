# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        
        # if not p and not q:
        #     return True
        # if not p or not q:
        #     return False
        
        # queue1=deque([p])
        # queue2=deque([q])
        # while queue1 and queue2:
        #     node1=queue1.popleft()
        #     node2=queue2.popleft()
        #     if node1 is None and node2 is None:
        #         continue
        #     if node1 is None or node2 is None or node1.val != node2.val:
        #         return False

        #     queue1.append(node1.left)
        #     queue2.append(node2.left)
        #     queue1.append(node1.right)
        #     queue2.append(node2.right)
        
        # return True

        #DFS
        def dfs(p,q):
            if not p and not q:
                return True
            if not p or not q:
                return False
            
            return p.val==q.val and dfs(p.left,q.left) and dfs(p.right,q.right)
        
        return dfs(p,q)


            