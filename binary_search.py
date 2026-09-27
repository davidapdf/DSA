def binary_search(nums, n):
    lo =0
    hi = len(nums)
    steps =0

    while lo < hi:
        steps +=1
        mid = int((lo+hi)/2)
        if nums[mid] == n:
            print("steps:", steps)
            return mid
        elif nums[mid] < n:
            lo = mid+1
        else:
            hi = mid
    return -1


a = range(0,2400)
binary_search(a,123)