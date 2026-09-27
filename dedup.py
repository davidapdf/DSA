nums1 = [1,2,2,1]
nums2 = [2,2,1]


nums3 = [4,9,5]
nums4 = [4,9]


def dedupArray(l1: list, l2:list) -> list:
    result ={}
    for i in l1:
        if result.get(i):
            result[i] +=1
        elif i in l2:
            result[i] = 1
    for i in l2:
        if result.get(i) and result.get(i) in l1:
            result[i] +=1
    return result

teste = dedupArray(nums1,nums2)
print(set(teste))


def dedupArray2(l1: list,l2: list) -> list:
    return list(set(l1) & set(l2))

print(dedupArray2(nums1,nums2))