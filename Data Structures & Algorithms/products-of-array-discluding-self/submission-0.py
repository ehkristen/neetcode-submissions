class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        totalProduct = math.prod(nums)
        c = nums.count(0)
        output = []
        if (c == 1):
            temp = nums.copy()
            for n in nums:
                if n != 0:
                    output.append(0)
                else:
                    temp.remove(0)
                    output.append(math.prod(temp)) 
        elif (c > 1):
            for n in nums:
                output.append(0) 
        else:
            for n in nums:
                output.append(totalProduct//n)
        return output


