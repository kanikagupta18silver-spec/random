C = [3, 2, 1, 4, 7, 5, 9 , 6, 6, 3, 4, 4, 3]

def counting_sort(arr):
    max = arr[0]

    for x in arr:
        if x > max:
            max = x

    counts = [0] * (max+1)

    for i in arr:
        counts[i] += 1

    x = 0
    for i in range(len(counts)):
        if counts[i] == 0: continue
        while counts[i] > 0:
            counts[i] -= 1
            arr[x] = i
            x += 1

    return arr
        


print(counting_sort(C))