def twoSum(nums: list[int], target: int) -> list[int]:
    maps = {}
    for i, v in enumerate(nums):
        complemento = target - v
        if complemento in maps:
            return [maps[complemento],i]
        else:
            maps[v]=i
    return [0]
nums = [2,7,11,15]
x = 9

print(twoSum(nums,x))