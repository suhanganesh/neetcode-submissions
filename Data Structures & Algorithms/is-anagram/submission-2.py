class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s)!=len(t)):
            return False
        values = {}
        for ch in s:
            values[ch] = values.get(ch,0)+1
        for ch in t:
            if ch not in values:
                return False
            values[ch]-=1
            if values[ch] < 0:
                return False
        return True