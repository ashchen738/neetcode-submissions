class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        start = 0
        maxLength = 0
        seenChars = set()
        for end in range(len(s)):
            while s[end] in seenChars:
                seenChars.remove(s[start])
                start += 1
            seenChars.add(s[end])
            maxLength = max(maxLength, end - start + 1)
        
        return maxLength