class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        r = 0
        l = 0 
        chars = set()
        max_len = 0

        while r < len(s):
            if s[r] in chars:
                while(s[r] in chars):
                    chars.remove(s[l])
                    l += 1        
            else:
                chars.add(s[r])
                if len(chars) > max_len:
                    max_len = len(chars)
                r +=1

        return max_len
