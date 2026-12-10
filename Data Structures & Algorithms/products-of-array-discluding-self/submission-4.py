"""
Given an integer array nums
eturn an array output 
where output[i] is the product of all the elements of nums except nums[i]
Each product is guaranteed to fit in a 32-bit integer.

so find all the products of the neighbors excluding ith number


input = [1 , 2, 4, 6]

list size? negatives? 
constraints:
2 <= num.length <= 100,000
-30 <= num[i] <= 30

output = [2 x 4 x 6, 1 x 4 x 6, 1 x 2 x 6, 1 x 2 x 4] = [48, 24, 12, 8]

brute force:
res = []
for i in nums:
    product = 1
    for j in nums:
        if j is not i (the indicies not the num):
            product = product * nums[j]
    res.append(product)
return []

we could do 2 lists, one figuring out the prefix and the suffix

prefix: find all the products right from an element
suffix: go backwords and find all the products left of the last one

prefix: [1, 1, 2, 8] left to right, inclusion of ith element
suffix: [48,24,6,1] right to left, inclusion of ith element 

[ 1 , 2 , 4 , 6]
    [1, 1, 2, 8]
[48, 24, 6, 1]

res = [48,24,12,8]
"""

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)

        prefix, suffix, res = [1] * n, [1] * n, [1] * n,

        for i in range(1, n):
            prefix[i] = prefix[i - 1] * nums[i - 1]
        for i in range(n-2, -1, -1):
            suffix[i] = suffix[i + 1] * nums[i + 1]
        for i in range(n):
            res[i] = prefix[i] * suffix[i]
        return res