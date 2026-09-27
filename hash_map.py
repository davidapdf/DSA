def cotainsDuplicates(nums: list[int]) -> bool:
    seen ={}
    for n in nums:
        if seen.get(n):
            print(seen.get(n))
            return True
        else: 
            seen[n] = 1
    return False

test = [1,2,3,4,5,6,7,8,2]

print(cotainsDuplicates(test))