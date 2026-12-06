from enum import Enum

class Roman(Enum):
    I = 1
    V = 5
    X = 10
    L = 50
    C = 100
    D = 500
    M = 1000

class Solution:
    def romanToInt(self, s: str) -> int:
        number = 0 
        i = 0 
        while(i<len(s)) : 
            current = getattr(Roman,s[i]).value
            if(i<len(s)-1) : 
                next = getattr(Roman,s[i+1]).value
            if  (i<len(s)-1) and current < next: 
                number += (next - current) 
                i += 2 
            else : 
                number += current 
                i += 1 
        return number
            

            