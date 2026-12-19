class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        l=[]
        for i in range(len(nums)):
            
            for j in range(i,len(nums)):
                l.append(nums[i:j+1])
           
        # return l
        count=0
        for i in l:
            x=max(i)
            y=min(i)
            count+=(x/y)
        return count




        