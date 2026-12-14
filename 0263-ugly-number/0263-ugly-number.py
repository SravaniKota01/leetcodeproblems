class Solution:
    def isUgly(self, n: int) -> bool:
        l=[2,3,5]
        if n<=0:
            return False
        while n%2==0:
            n=n//2
        while n%3==0:
            n=n//3
        while n%5==0:
            n=n//5
        return n==1
