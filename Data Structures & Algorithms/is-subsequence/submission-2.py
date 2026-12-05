class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:

        if len(s) == 0:
            return True
        if len(s) > len(t):
            return False

        s_idx, count = 0, 0

        for char in t:
            if char == s[s_idx]:
                count += 1
                s_idx += 1
            if count == len(s):
                return True
        
        return False