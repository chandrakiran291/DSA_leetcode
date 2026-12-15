class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        sum = 0
        subsets = []
        result=[]
        def subset(i):
            if i==len(nums):
                result.append(subsets.copy())
                return
            
            subsets.append(nums[i])
            subset(i+1)

            subsets.pop()
            subset(i+1)
        subset(0)

        for sub in result:
            xor=0
            for i in sub:
                xor ^=i
            sum += xor
        
        return sum