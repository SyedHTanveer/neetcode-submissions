class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        #we literally just need to return the concat of the array..., its copy and pasting it to the end
        ans = [0] * (2 * len(nums))
        for i, num in enumerate(nums):
            ans[i] = ans[i + len(nums)] = num
        return ans