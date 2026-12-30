class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d={}
        for i in arr:
            d[i]=d.get(i,0)+1
        count =0 
        for i in arr:
            if d[i]==1:
                count+=1
            if count ==k:
                return i
        return ""