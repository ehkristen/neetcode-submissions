class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        totalProduct = 0
        c = nums.count(0)
        if (c == 0):
            totalProduct = math.prod(nums)
        output = []
        
        for n in nums:
            if (c==1):
                if n != 0:
                    output.append(0)
                else:
                    temp = nums.copy()
                    temp.remove(0)
                    output.append(math.prod(temp))
            elif (c > 1):
                output.append(0)
            else:
                output.append(totalProduct//n)
        return output


