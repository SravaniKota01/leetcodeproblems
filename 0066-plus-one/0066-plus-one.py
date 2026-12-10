class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        n=0
        l=len(digits)
        for i in range(l):
            n=n*10+digits[i]
        d=n+1
        l=list(str(d))
        for i in range(len(l)):
            l[i]=int(l[i])
        return l