class Solution:
    def isHappy(self, n: int) -> bool:   
        seen = []
        while n != 1:
            if n in seen:
                return False
            seen.append(n)
            total = 0
            for i in str(n):
                total += int(i) * int(i)
            n = total
        return True