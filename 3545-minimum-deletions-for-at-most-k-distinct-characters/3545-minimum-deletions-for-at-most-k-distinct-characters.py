class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d={}
        for i in s:
            d[i]=d.get(i,0)+1
        total=[]
        for val in d.values():
            total.append(val)
        total.sort()
        n = len(total)
        print(total)
        ans=0
        if k<n:
            for i in range(n-k):
                ans+=total[i]
        return ans
        