class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        for i in range(len(nums)):
            if target not in nums:
                nums.append(target)
        nums.sort()

        ans=0
        for i in range(len(nums)):
            if nums[i]==target:
                ans=i
        return ans

        