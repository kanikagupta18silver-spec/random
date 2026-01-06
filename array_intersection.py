
def intersection(nums1: list[int], nums2: list[int] ) -> list[int]:
    nums3 = []
    
    for x in range(0, len(nums1)):
        
        for y in range(0, len(nums2)):
            if nums1[x] == nums2[y]:
                if not nums1[x] in nums3:
                    nums3.append(nums1[x])
                else:
                    continue
            else:
                continue

    return nums3      

print(intersection([1,2,2,1], [2,2]))
print(intersection([4,9,5], [9,4,9,8,4]))
print(intersection([1,2,3,4,5], [6,7,8,9,10]))


    