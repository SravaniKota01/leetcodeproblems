class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        for i in range(n.bit_length()):
            if 2**i==n:
                return True
        return False
        