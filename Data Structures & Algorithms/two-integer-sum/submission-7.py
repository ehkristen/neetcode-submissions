class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        difference = {}
        for i, n in enumerate(nums):
            difference[n] = i

        for i, n in enumerate(nums):
            diff = target - n
            if diff in difference and difference[diff] != i:
                return [i, difference[diff]]
        return []
                
            
