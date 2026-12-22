class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:

        m = len(image)
        n = len(image[0])
        orig = image[sr][sc]

        if orig == color:
            return image

        def dfs(i,j):

            if i<0 or j<0 or i>=m or j>=n:
                return

            if image[i][j]!=orig:
                return

            image[i][j] = color
            dfs(i-1,j)
            dfs(i+1,j)
            dfs(i,j-1)
            dfs(i,j+1)
        dfs(sr,sc)
        return image









"""

        # here m and n are the rows and columns 
        m = len(image)
        n = len(image[0])
        old = image[sr][sc]
        if old == color:
            return image
        q = []
        q.append([sr,sc])
        directions = [[0,1],[1,0],[0,-1],[-1,0]]
        while(len(q)>0):
            r,c = q.pop(0)
            image[r][c] = color
            for dr,dc in directions:
                #nr and nc is the new row and the new column
                nr = r + dr
                nc = c + dc
                if(0 <= nr < m and 0 <= nc < n and image[nr][nc] == old):
                    image[nr][nc] = color
                    q.append([nr,nc])
        return image

"""
        