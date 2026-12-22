class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        mpp={} 

        for i in s:

            if i in mpp:
                mpp[i]+=1 
            else:
                mpp[i]=1 
        
        counts=list(mpp.values()) 
        counts.sort()  

        d=len(counts)-k 

        if d<=0:
            return 0 
        
        else:
            return sum(counts[:d])
