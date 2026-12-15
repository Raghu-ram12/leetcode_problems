class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        
        rows,cols=len(land),len(land[0]) 
        visited=set() 

        def dfs(y,x,box):

            if y<0 or y>=rows or x<0 or x>=cols:
                return  
            
            if land[y][x]==0 or (y,x) in visited:
                return  
            
            visited.add((y,x)) 
            box[0] = min(box[0], x)
            box[1] = max(box[1], x)
            box[2] = min(box[2], y)
            box[3] = max(box[3], y) 

            for dy,dx in [(1,0),(-1,0),(0,1),(0,-1)]:
                dfs(y+dy,x+dx,box) 
            
        result=[]
        for y in range(rows):

            for x in range(cols):

                if land[y][x]==1 and (y,x) not in visited:
                    box=[x,x,y,y] 
                    dfs(y,x,box) 
                    min_x, max_x, min_y, max_y = box
                    result.append([min_y, min_x, max_y, max_x]) 
        

        return result



