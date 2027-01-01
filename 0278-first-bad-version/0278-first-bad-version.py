# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        l,h=1,n
        bad=n
        while l<=h:
            mid = h-(h-l)//2
            if isBadVersion(mid):
                bad = mid
                h=mid-1
            else:
                l=mid+1
        return bad