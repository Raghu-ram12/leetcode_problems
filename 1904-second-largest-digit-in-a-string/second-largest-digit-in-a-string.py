import math
class Solution:
    def secondHighest(self, s: str) -> int:
        digits=set()
    
        for d in s:

            if d.isdigit():
                digits.add(int(d))  
        
        
        first=-1 
        second=-1
    
        for d in list(digits):
            if d>first:
                second=first
                first=d 
            elif d>second:
                second=d 
        
        return second
       

            
        