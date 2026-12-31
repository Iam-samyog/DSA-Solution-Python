class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        
        l,r=0,len(matrix)-1
        while l<r:
            matrix[l],matrix[r]=matrix[r],matrix[l]
            l+=1
            r-=1
        
        #0(n^2)
        for i in range(len(matrix)):
            for j in range(i,len(matrix)):
                matrix[i][j],matrix[j][i]=matrix[j][i],matrix[i][j]
        
