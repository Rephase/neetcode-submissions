class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        productAll = 1
        productNonZero = 1 # product of nonzero nums
        res = []
        copy = nums[:] # true copy

        # if two 0's, then result will be all 0's
        if (len(nums) >= 2) and (0 in copy):
            copy.remove(0)
            if 0 in copy:
                return [0] * len(nums)
        
        # calculate products
        for num in nums:
            if num != 0:
                productNonZero *= num
            productAll *= num
        
        # append correct products using division
        for num in nums:
            if num != 0:
                res.append(int(productAll / num))
            else:
                res.append(productNonZero)
        
        return res