from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        tup = [num for num, count in counts.most_common() for _ in range(count)]
        pointer = 0
        prevNum = 0
        output: List[int] = []
        for i in range (1, k+1):
            currNum = tup[pointer]
            if pointer == 0:
                output.append(currNum)
                prevNum = currNum
                pointer += 1
            else:
                while (currNum == prevNum):
                    pointer += 1
                    currNum = tup[pointer]
                if currNum not in output:    
                    output.append(currNum)
                prevNum = currNum
                pointer += 1
        return output
