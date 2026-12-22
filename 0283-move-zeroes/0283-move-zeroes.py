class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        zero_count = 0
        while 0 in nums:
            nums.remove(0)
            zero_count += 1
        i = 0
        while i < zero_count:
            nums.append(0)
            i += 1
             



        