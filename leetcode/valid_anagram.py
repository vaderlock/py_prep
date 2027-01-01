class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(t) != len(s): return False
        
        chars = {}

        for i in t:
            chars[i] = chars.get(i,0) + 1

        for i in s:
            if i not in chars or chars[i] == 0:
                return False
            chars[i] -= 1
        return True