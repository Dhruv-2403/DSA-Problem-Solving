class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        # return len(nums)-len(set(nums))
        
        d={}
        count=0
        for i in range(len(nums)):
            x=d.get(nums[i],0)
            if x>0:

                count+=1

            if nums[i] not in d:
                d[nums[i]]=1
            else:
                d[nums[i]]+=1
        return count


        