class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        dt=defaultdict(int)
        n=len(nums)
        def total(num):
            x=0
            while num>0:
                x+=num%10
                num=num//10
            
            return x
        # return(total(52))
        count=0
        for i in range(d,n):
            dt[total(nums[i-d])]+=1
            count+=dt[total(nums[i])]
        return count


        