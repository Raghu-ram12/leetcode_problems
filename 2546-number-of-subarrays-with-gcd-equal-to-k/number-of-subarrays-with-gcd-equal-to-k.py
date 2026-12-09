class Solution:
    def subarrayGCD(self, nums: list[int], k: int) -> int:

        n=len(nums) 
        count=0
        for i in range(n):
            gcd=0
            for j in range(i,n):
                
                gcd=math.gcd(gcd,nums[j]) 

                if gcd==k:
                    count+=1 
        
        return count

             
