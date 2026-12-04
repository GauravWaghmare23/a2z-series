matrix = [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]

for i in range(len(matrix)):
    print(matrix[i])

for i in range(len(matrix)):
    for j in range(i+1,len(matrix[i])):
        matrix[i][j],matrix[j][i] = matrix[j][i],matrix[i][j]
        
for i in range(len(matrix)):
    print(matrix[i])

for i in range(len(matrix)):
    start = 0
    end = len(matrix[i]) - 1
    while start < end:
        matrix[i][start],matrix[i][end] = matrix[i][end],matrix[i][start]
        start += 1
        end -= 1
        
for i in range(len(matrix)):
    print(matrix[i])