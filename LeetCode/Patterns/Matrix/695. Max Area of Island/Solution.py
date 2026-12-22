class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        
        m = len(grid)
        n = len(grid[0])
        max_area = 0  

        def dfs(i, j):
            
            if i < 0 or j < 0 or i >= m or j >= n or grid[i][j] == 0:
                return 0
            
            grid[i][j] = 0        
           
            return (1 + dfs(i - 1, j) +  # up
                        dfs(i + 1, j) +  # down
                        dfs(i, j - 1) +  # left
                        dfs(i, j + 1))   # right

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                  
                    max_area = max(max_area, dfs(i, j))
                    
        return max_area










        """
        m = len(grid)
        n = len(grid[0])
        maxi = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:    
                    grid[i][j] = 0
                    q = []
                    q.append([i,j])
                    count = 0
                    while(len(q)>0):
                        r,c = q.pop(0)
                        count += 1
                        directions = [[0,1],[1,0],[-1,0],[0,-1]]
                        for dr,dc in directions:
                            nr = r+dr
                            nc = c+ dc
                            if(0<=nr<m and 0<=nc<n and grid[nr][nc] == 1):
                                grid[nr][nc]= 0
                                q.append([nr,nc])
                    maxi = max(maxi,count)

        return maxi
        

        """