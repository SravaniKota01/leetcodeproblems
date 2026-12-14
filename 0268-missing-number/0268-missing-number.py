class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        l=[]
        for i in range(len(nums)+1):
            if i not in l:
                l.append(i)
        for i in range(len(nums)+1):
            if l[i] not in nums:
                return l[i]
        