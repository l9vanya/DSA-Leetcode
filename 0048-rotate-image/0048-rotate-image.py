class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        r=len(matrix)
        c=len(matrix[0])
        new=[[0]*c for _ in range(r) ]
        for i in range(r):
            for j in range(c):
                k=r-1-i
                new[j][i]=matrix[k][j]
        for i in range(r):
            for j in range(c):
                matrix[i][j]=new[i][j]
                
        