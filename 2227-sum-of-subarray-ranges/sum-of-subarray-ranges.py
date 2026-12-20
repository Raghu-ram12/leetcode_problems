class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n=len(nums)
        ans=0
        for i in range(n):
            min_=max_=nums[i]
            for j in range(i,n):
                max_=max(nums[j],max_) 
                min_=min(nums[j],min_) 
                ans+=(max_-min_) 
        
        return ans
