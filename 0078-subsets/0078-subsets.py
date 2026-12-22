class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = []
        s = []
        def subset(i, s):
            if i==len(nums):
                result.append(s.copy())
                return
            
            s.append(nums[i])
            subset(i+1, s)
            s.pop()
            subset(i+1, s)
        
        subset(0, s)
        return result