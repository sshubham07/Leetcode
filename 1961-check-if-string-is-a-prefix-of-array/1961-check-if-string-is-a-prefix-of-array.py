class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n = len(s)
        temp=''
        for i in range(len(words)):
            temp+=words[i]
            if len(temp)>=n:
                break
        return temp==s