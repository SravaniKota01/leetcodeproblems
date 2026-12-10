class Solution:
    def hammingWeight(self, n: int) -> int:
        binary=format(n,'b')
        l=list(binary)
        c=0
        for i in l:
            if int(i)==1:
                c+=1
        return c
