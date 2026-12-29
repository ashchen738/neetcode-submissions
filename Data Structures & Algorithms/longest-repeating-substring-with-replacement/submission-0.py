from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # AABCABB
        start = 0
        maxFreq = 0
        freqCounts = defaultdict(int)
        maxLength = 0
        for end in range(len(s)):
            freqCounts[s[end]] += 1
            maxFreq = max(maxFreq, freqCounts[s[end]])
            while (end - start - maxFreq + 1) > k:
                freqCounts[s[start]] -= 1
                if freqCounts[s[start]] == 0:
                    del freqCounts[s[start]]
                start += 1
            maxLength = max(maxLength, end - start + 1)
        
        return maxLength