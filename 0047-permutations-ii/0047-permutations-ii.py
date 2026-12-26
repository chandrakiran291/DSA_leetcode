class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        result = []
        used = [False]*len(nums)
        def backtrack(path):
            if len(path)==len(nums):
                result.append(path.copy())
                return 
            
            for i in range(len(nums)):
                if used[i]:
                    continue
                
                used[i] = True
                path.append(nums[i])
                backtrack(path)
                path.pop()
                used[i] = False
            
        backtrack([])
        unique = list(set(tuple(x) for x in result))
        return unique