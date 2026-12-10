class Solution:
    def smallestRepunitDivByK(self, k: int) -> int:
        count=1 
        n=1 
        while n%k!=0:

            if k%2==0 or k%5==0:
                return -1 
            count+=1
            n=(n*10+1)%k 
        
        return count