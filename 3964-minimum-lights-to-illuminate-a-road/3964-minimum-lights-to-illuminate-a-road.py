class Solution(object):
    def minLights(self, lights):
        n=len(lights)
        diff=[0]*(n+1)

        for i,p in enumerate(lights):
            if p:
                l=max(0,i-p) 
                r=min(n-1,i+p) 
                diff[l]+=1
                diff[r+1]-=1
        cur=0
        ans=0
        dark_len=0
        for i in range(n):
            cur+=diff[i]
            if cur==0:
                dark_len+=1 
            else:
                ans+=(dark_len+2)//3 
                dark_len=0
        ans+=(dark_len+2)//3 
        return ans
                    