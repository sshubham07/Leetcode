class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        d={}
        for i in edges:
            d[i[0]]=d.get(i[0],0)+1
            d[i[1]]=d.get(i[1],0)+1
        n = len(d)
        for i in d.keys():
            if d[i]==n-1:
                return i
        return -1
