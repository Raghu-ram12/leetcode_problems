class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:

        mapp={} 
        for s in arr:
            if s in mapp:
                mapp[s]+=1 
            else:
                mapp[s]=1 
        
        arr=[]
        for s,v in mapp.items(): 

            if v==1:
                arr.append(s) 
        
        
        if(len(arr))<k: return ""

        return arr[k-1]



            



            

            

        