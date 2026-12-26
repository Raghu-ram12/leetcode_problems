class Solution(object):
    def toggleLightBulbs(self, bulbs):

        mpp={} 

        for i in bulbs:
            if i in mpp:
                mpp[i]+=1  
            else:
                mpp[i]=1 
        
        ans=[]
        for k,v in mpp.items():

            if v%2!=0:
                ans.append(k) 
        
        return sorted(ans)

            
        