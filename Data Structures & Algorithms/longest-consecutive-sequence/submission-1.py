class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = list(set(nums))
        nums.sort()

        if nums == []:
            return 0

        res, buffy = 1, 1
        for i in range(len(nums)-1):
            
            if nums[i+1] == nums[i] + 1:
                buffy += 1
            else:
                buffy = 1
            
            res = max(res, buffy)
        
        return res
