class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []
        def a_prod(x):
            prod = 1
            for i in x:
                prod *= i
            return prod

        for i in range(len(nums)):
            prody = a_prod(nums[:i]+nums[i+1:])
            res.append(prody)
        
        return res