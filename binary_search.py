A = [-3, -4, -5, 0, 1, 2, 3, 4]

def binary_search(arr, target):

    n = len(arr)
    l, r = 0, n - 1

    while l <= r:
        m = l + ((r-l) // 2)

        if arr[m] == target:
            return True
        
        elif target < arr[m]:
            r = m - 1

        else:
            l = m + 1

    return False

# print(binary_search(A, 100))
# print(binary_search(A, 3))

# Condition based

B = [False, False, True, True, True, True, True]
C = [False, False, False, False, True, True, True, True]

def binary_search_condition(arr):

    n = len(arr)
    l, r = 0, n - 1


    while l < r:
        m = (l + r) // 2
        
        if arr[m]:
            r = m
        else:
            l = m + 1

    return l


print(binary_search_condition(B))
print(binary_search_condition(C))
    
