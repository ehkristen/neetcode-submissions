class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        totalProduct = 0
        c = nums.count(0)
        if (c == 0):
            totalProduct = math.prod(nums)
        elif (c == 1):
            temp = nums.copy()
            temp.remove(0)
            totalProduct = math.prod(temp)
        output = []
        
        for n in nums:
            if (c==1):
                if n != 0:
                    output.append(0)
                else:
                    output.append(totalProduct)
            elif (c > 1):
                output.append(0)
            else:
                output.append(totalProduct//n)
        return output


