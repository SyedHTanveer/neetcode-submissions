class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        sums = {}

        for idx, num in enumerate(nums):
            ans = target - num
            if ans in sums:
                return [sums[ans], idx]
            sums[num] = idx