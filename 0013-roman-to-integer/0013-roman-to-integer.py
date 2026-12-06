class Solution:
    def romanToInt(self, s: str) -> int:
        values = {'I': 1, 'V': 5, 'X': 10, 'L': 50,
                  'C': 100, 'D': 500, 'M': 1000}
        number = 0
        i = 0
        while i < len(s):
            current = values[s[i]]
            if i + 1 < len(s) and current < values[s[i + 1]]:
                number += values[s[i + 1]] - current
                i += 2
            else:
                number += current
                i += 1
        return number