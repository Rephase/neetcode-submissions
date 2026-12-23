class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        productAll = 1
        productNonZero = 1
        res = []
        copy = nums[:]

        if (len(nums) >= 2) and (0 in copy):
            copy.remove(0)
            if 0 in copy:
                return [0] * len(nums)
        
        for num in nums:
            if num != 0:
                productNonZero *= num
            productAll *= num
        
        for num in nums:
            if num != 0:
                res.append(int(productAll / num))
            else:
                res.append(productNonZero)
        
        return res