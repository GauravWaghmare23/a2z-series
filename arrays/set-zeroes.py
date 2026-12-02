matrix = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]

row = [False] * len(matrix)         # [False, False, False]
column = [False] * len(matrix[0])   # [False, False, False]

for i in range(len(matrix)):
    for j in range(len(matrix[0])):
        if matrix[i][j] == 0:
            row[i] = True
            column[j] = True

# row    = [False, True, False]
# column = [False, True, False]

for i in range(len(matrix)):
    for j in range(len(matrix[0])):
        if row[i] == True or column[j] == True:
            matrix[i][j] = 0



# Let i = 0

# j = 0:
# row[0] = False
# column[0] = False
# Both are False, therefore matrix[0][0] = 1

# j = 1:
# row[0] = False
# column[1] = True
# One is True, therefore matrix[0][1] = 0

# j = 2:
# row[0] = False
# column[2] = False
# Both are False, therefore matrix[0][2] = 1

# Matrix after i = 0:
# [[1, 0, 1],
#  [1, 0, 1],
#  [1, 1, 1]]


# Let i = 1

# j = 0:
# row[1] = True
# column[0] = False
# One is True, therefore matrix[1][0] = 0

# j = 1:
# row[1] = True
# column[1] = True
# Both are True, therefore matrix[1][1] = 0

# j = 2:
# row[1] = True
# column[2] = False
# One is True, therefore matrix[1][2] = 0

# Matrix after i = 1:
# [[1, 0, 1],
#  [0, 0, 0],
#  [1, 1, 1]]


# Let i = 2

# j = 0:
# row[2] = False
# column[0] = False
# Both are False, therefore matrix[2][0] = 1

# j = 1:
# row[2] = False
# column[1] = True
# One is True, therefore matrix[2][1] = 0

# j = 2:
# row[2] = False
# column[2] = False
# Both are False, therefore matrix[2][2] = 1

# Final matrix:
# [[1, 0, 1],
#  [0, 0, 0],
#  [1, 0, 1]]

print(matrix)

# Output:
# [[1, 0, 1],
#  [0, 0, 0],
#  [1, 0, 1]]

# Time Complexity: O(m * n)
# Space Complexity: O(m + n)