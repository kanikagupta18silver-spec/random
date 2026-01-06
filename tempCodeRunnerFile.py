matrix = [[5,2,4],[3,0,5],[0,7,2]]

def traverse_matrix(matrix):
    row = len(matrix)
    column = len(matrix[0])
    return (row, column)


# down or right

# def paths_matrix(matrix, k):
#     row, column = traverse_matrix(matrix)

def unit_traverse(matrix: list[int], n: int):
    row, column = traverse_matrix(matrix)

    r = row // n
    c = (column % n) - 1
    return str(matrix[r][c])

print(unit_traverse(matrix, 1))
print(unit_traverse(matrix, 2))
print(unit_traverse(matrix, 3))
print(unit_traverse(matrix, 4))
print(unit_traverse(matrix, 5))
print(unit_traverse(matrix, 6))


    
