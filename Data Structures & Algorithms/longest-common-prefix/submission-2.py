"""
input: [strs]
output: str


strs = ["bat","bag","bank","band"]

output: "ba"

find the letters that have the most common chars
bat
bag
bank
band

sort, then find the most common with the first and second?



"""

class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if len(strs) == 1:
            return strs[0]
        
        strs = sorted(strs)

        for i in range(min(len(strs[0]), len(strs[-1]))):
            if strs[0][i] != strs[-1][i]:
                return strs[0][:i]
        
        return strs[0]