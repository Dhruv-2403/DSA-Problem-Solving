class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        count=0
        for i in range(len(nums)):
            x=nums[i]
            y=nums[i]
            for j in range(i,len(nums)):
                x=max(x,nums[j])
                y=min(y,nums[j])
                count+=x-y
        return count
        