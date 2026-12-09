"""
Design an algorithm:

encode a list of strings to a string.
decoded back to the original list of strings

Machine 1: encode_string = encode(strs)
Machien 2: decoded_string = decode(encodedstr)

constrains:
string can be empty
length of the string list can be empty as well
any ASCII chars meaning 1,A,a


so we need to make sure to encode it, the decode on the other end

["Hello","World"]

["1Hello#World", ""]

["12#hello", "123#@!"]

we need a deliminator, so something to say what to expect and when to start

Hello, World

becomes 5#Hello5#World


"""

class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for s in strs:
            encoded_string += str(len(s)) + "#" + s
        return encoded_string

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1

            length = int(s[i:j])
            start = j + 1
            end = start + length

            res.append(s[start:end])
            i = end
        
        return res
