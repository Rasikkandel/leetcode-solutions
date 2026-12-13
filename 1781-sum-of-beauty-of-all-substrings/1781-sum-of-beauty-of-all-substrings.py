from collections import Counter
class Solution:
    def beautySum(self, s: str) -> int:

    #   Brute Approach 
    #     subs = [] 
    #     ans = 0 
    #     for i in range(len(s)) : 
    #         for j in range(i+1,len(s)) : 
    #             subs.append(s[i:j+1]) 
    #     for substring in subs :  
    #             counts = Counter(substring)
    #             max_freq = max(counts.values())
    #             min_freq = min(counts.values())
    #             ans += (max_freq - min_freq)
    #     return ans
        ans = 0 
        n = len(s) 
        for i in range(n) : 
            freq = [0] * 26 
            mx = 0 
            for j in range(i,n) : 
                k = ord(s[j]) - ord('a') 
                freq[k] += 1 
                mx = max(mx,freq[k]) 
                mn = min(f for f in freq if f) 
                ans += mx - mn 
        return ans 
