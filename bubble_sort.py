def recursive(arr):
    if len(arr) <= 1:
        return True
    
    return arr[0] <= arr[1] and recursive(arr[1:])

arr = [64, 34, 25, 12, 22, 11, 90]
a = [34, 64, 78, 93]

def bubble_sort(arr):
    flag = True
    while flag:
        flag = False


        for i in range(1, len(arr)-1):

            if arr[i] < arr[i-1]:
                flag = True

                temp = arr[i-1]
                arr[i-1] = arr[i]
                arr[i] = temp
            else:
                continue

    return arr

print(bubble_sort(arr))


	
		
