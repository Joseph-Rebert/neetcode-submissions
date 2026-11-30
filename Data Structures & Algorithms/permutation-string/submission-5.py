class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        need = [0] * 26
        for char in s1:
            need[ord(char) - ord('a')] += 1
        
        l = 0
        r = 0
        window = [0] * 26
        window[ord(s2[l]) - ord('a')] += 1

        # set first window
        while r - l < len(s1) - 1:
            r += 1
            window[ord(s2[r]) - ord('a')] += 1
        if window == need:
            return True
        
        while r < len(s2) - 1:
            r += 1
            window[ord(s2[r]) - ord('a')] += 1
            window[ord(s2[l]) - ord('a')] -= 1
            l += 1
            if window == need:
                return True
        
        return False

        

        
            