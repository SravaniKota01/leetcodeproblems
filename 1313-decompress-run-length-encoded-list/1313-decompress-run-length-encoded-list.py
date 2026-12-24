class Solution:
    def decompressRLElist(self, nums: List[int]) -> List[int]:
        result = [nums[i+1] for i in range(0, len(nums), 2)
                  for j in range(nums[i])]
        return result
             
            
    
              