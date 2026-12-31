class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:

        mpp={}
        for edge in edges:
            a,b=edge 
            if a in mpp:
                mpp[a]+=1 
            else:
                mpp[a]=1 
            
            if b in mpp:
                mpp[b]+=1 
            else:
                mpp[b]=1 

        
        return max(mpp,key=mpp.get)


            