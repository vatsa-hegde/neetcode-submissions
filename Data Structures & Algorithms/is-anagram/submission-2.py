class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        cnts = Counter(s)
        cntt = Counter(t)
        return cnts == cntt
        