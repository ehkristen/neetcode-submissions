class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        prev_int = None
        temp = None
        currCount = 0
        consecutive_seq = 0
        for num in nums:
            if prev_int is None:
                prev_int = num
                currCount = 1
            else:
                temp = (num - prev_int)
                if (temp > 1):
                    consecutive_seq = max(currCount, consecutive_seq)
                    currCount = 1
                    prev_int = num
                elif temp == 1:
                    prev_int = num
                    currCount += 1
                elif temp == 0:
                    continue
        consecutive_seq = max(currCount, consecutive_seq)
        return consecutive_seq

