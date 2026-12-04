class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        def sort_triplets(dicty, a, b, c):
            tup = (a, b, c)
            if tup in dicty:
                dicty[tup] += 1
            else:
                dicty[tup] = 1
            return dicty
        
        res = {}
        for i in range(len(nums)-2):
            if i > 0 and nums[i] == nums[i-1]: continue
            target = -nums[i]
            left, right = i + 1, len(nums) - 1
            while left < right:
                current_sum = nums[left] + nums[right]
                if current_sum == target:
                    res = sort_triplets(res, nums[i], nums[left], nums[right])
                    left += 1
                    right -= 1
                elif current_sum < target:
                    left += 1
                else:
                    right -= 1
        
        listy = []
        for k in res:
            listy.append(list(k))
        
        return listy