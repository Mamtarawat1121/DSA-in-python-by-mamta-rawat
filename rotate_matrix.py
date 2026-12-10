# brute force

matrix = [[1, 2, 3, 4],
          [5, 0, 7, 8],
          [9, 10, 11, 12],
          [13, 14, 0, 16]]
print("Original matrix:")
for row in matrix:
    print(row)

def rotate_matrix(matrix):
    

 n = len(matrix)
 result = [[0 for _ in range(n)] for _ in range(n)]
 for i in range(0, n):
    for j in range(0, n):
        result[j][n - 1 - i] = matrix[i][j] 
    return result    

print(rotate_matrix(matrix))

    