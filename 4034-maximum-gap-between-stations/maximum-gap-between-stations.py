class Solution:
    def maximumGap(self, skill: str, station: str) -> int:
        n=len(skill)
        l=[0]*(n)
        r=[0]*n

        j =0
        for i in range(len(skill)):
            while (station[j]!=skill[i]):
                j+=1
            l[i]=j
            j+=1

        j=len(station)-1
        for i in range(len(skill)-1,-1,-1):
            while station[j]!=skill[i]:
                j-=1
            r[i]=j
            j-=1
        x=0
        for i in range(n-1):
            x=max(x,r[i+1]-l[i])
        return x
        


            


