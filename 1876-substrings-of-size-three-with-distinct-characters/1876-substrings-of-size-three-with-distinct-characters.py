class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        n=len(s)
        l=0
        ans=0
        k=3
        d={}
        for r in range(n):
            if s[r] not in d:
                d[s[r]]=1
            else:
                d[s[r]]+=1

            if r-l==k:
                d[s[l]]-=1
                if d[s[l]]==0:
                    d.pop(s[l])                
                l+=1
            if len(d)==k:
                ans+=1
        return ans

      

        