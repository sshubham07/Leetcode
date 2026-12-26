class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        s=set()
        for i in bulbs:
            s.add(i) if i not in s else s.remove(i)
        s=list(s)
        s.sort()
        return s