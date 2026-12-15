class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        prevSeen = set()
        for num in nums:
            if not prevSeen:
                prevSeen.add(num)
            elif (num in prevSeen):
                return True
            else:
                prevSeen.add(num)
        return False

