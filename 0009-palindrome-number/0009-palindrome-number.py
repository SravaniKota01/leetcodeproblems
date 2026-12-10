class Solution:
    def isPalindrome(self, x: int) -> bool:
        l=x
        s=str(l)
        n=len(s)
        sum=0
        while(x>0):
            d=x%10
            sum=sum*10+d
            x=x//10
        if str(sum)==s:
            return True
        else:
            return False

            
        