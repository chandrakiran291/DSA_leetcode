class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        result = []
        nums.sort()
        def subset(i, s):
            if i==len(nums):
                result.append(s.copy())
                return 
            
            s.append(nums[i])
            subset(i+1, s)

            s.pop()
            while i+1<len(nums) and nums[i]==nums[i+1]:
                i+=1
            subset(i+1, s)
        
        subset(0, [])

        return result