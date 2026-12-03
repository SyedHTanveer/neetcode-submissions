"""
Given an array of strings strs

group all anagrams together into sublists.
 - anagram is a string that contains the exact same characters as another string
 -  order of the characters can be different
turn the output in any order.

length will be 1, and all chars are lowercase

Input: strs = ["act","pots","tops","cat","stop","hat"]
asn = [["hat"],["act", "cat"],["stop", "pots", "tops"]]

act = [0 * 26] = chance a , c, t = ord(a) - ord(a), ord(c) - ord(a), ord(t) - ord(a)
"""
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] += 1
            res[tuple(count)].append(s)
        return list(res.values())
        