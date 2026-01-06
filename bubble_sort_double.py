def bubble_sort(arr: list[int]):
    flag = True
    while flag:
        flag = False
        for i in range(1, len(arr)):
            if arr[i-1] > arr[i]:
                flag = True
                temp = arr[i-1]
                arr[i-1] = arr[i]
                arr[i] = temp

    return arr

print(bubble_sort([6, 4, 2, 22, 46, 34]))
