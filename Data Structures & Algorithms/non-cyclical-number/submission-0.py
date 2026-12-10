class Solution:
    def isHappy(self, n: int) -> bool:
        
        seen = set()
        num = str(n)

        while True:
            total = 0
            for d in num:
                total += int(d) ** 2
            if total == 1:
                return True
            if total in seen:
                return False
            seen.add(total)
            num = str(total)