"""

Given an integer array num

return: [i .. n] where [i] = left:i-1 ** i+1:right = i excluding i

so all elements multiplied excluding the current one

input nums = [1, 2, 4 ,6]
output : [2**4**6, 1**4**6, 1**2**6, 1**2**4]


"""

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * (len(nums))

        prefix = 1
        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]
        return res