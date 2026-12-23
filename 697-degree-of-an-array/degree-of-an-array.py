class Solution:
    def findShortestSubArray(self, nums: list[int]) -> int: 

        mpp={} 

        for i in nums:
            if i in mpp:
                mpp[i]+=1 
            else:
                mpp[i]=1
          
        degree=max(mpp.values())  
        
        n=len(nums)
        left=0 
        min_length=n 
        freq={} 
        for right in range(n):

            if nums[right] in freq:

                freq[nums[right]]+=1 
            else:

                freq[nums[right]]=1

            while max(freq.values())==degree:

                min_length=min(min_length,right-left+1)
                freq[nums[left]]-=1
                left+=1  

        
        return min_length






        