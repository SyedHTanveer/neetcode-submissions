class Solution:
    def isValid(self, s: str) -> bool:
        
        closePairs = {
            "]":"[",
            ")":"(",
            "}":"{"
        }

        stack = []

        for bracket in s:
            if bracket in closePairs:
                # Closing bracket: check if stack is non-empty and top matches
                if stack and stack[-1] == closePairs[bracket]:
                    stack.pop()
                else:
                    return False
            else:
                # Opening bracket: push onto the stack
                stack.append(bracket)


        return True if len(stack) == 0 else False