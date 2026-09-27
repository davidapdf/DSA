from collections import defaultdict
from typing import List


def subarraySum(nums: List[int], k: int) -> int:
    count = 0
    prefix_sum = 0
    freq = defaultdict(int)
    freq[0] =1

    for num in nums:
        prefix_sum += num
        count += freq[prefix_sum-k]
        freq[prefix_sum] += 1

    return count



def subarraySumHard(nums: List[int],k: int) ->int:
    count = 0
    t_array = len(nums)

    for num in range(t_array):
        current_sum =0

        for j in range(num,t_array):
            current_sum += nums[j]

            if current_sum == k:
                count +=1

    return count



nums = [1,1,-1,-1,1,1]
k=2

print(subarraySum(nums,k))
print(subarraySumHard(nums,k))


