class Solution:
    def reverseBits(self, n: int) -> int:
        binary1=format(n,'032b')
        binary2=binary1[::-1]
        ans=int(binary2,2)
        return ans

        