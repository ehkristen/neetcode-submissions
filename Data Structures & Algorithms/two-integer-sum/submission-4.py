class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        difference = {}
        for i in range(len(nums)):
            diff = target - nums[i]
            difference[i] = diff

        for key, value in difference.items():
            if value in nums:
                j = nums.index(value)
                if key != j:
                    if key < j:
                        return [key, j]
                    else:
                        return [j, key]
                
            
