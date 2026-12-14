class Solution:
    def isHappy(self, n: int) -> bool:
        l=[]
        while n!=1:
            if n in l:
                return False
            l.append(n)
            sum=0
            while n>0:
                d=n%10
                sum+=d**2
                n=n//10
            n=sum
        return True


            
        