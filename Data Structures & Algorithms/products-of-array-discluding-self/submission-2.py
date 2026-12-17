class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        totalProduct = math.prod(nums)
        c = nums.count(0)
        output = []
        if c > 1 :
            return [0] * len(nums)
        for n in nums:
            if (c==1):
                if n != 0:
                    output.append(0)
                else:
                    temp = nums.copy()
                    temp.remove(0)
                    output.append(math.prod(temp))
            else:
                output.append(totalProduct//n)
                
        return output


