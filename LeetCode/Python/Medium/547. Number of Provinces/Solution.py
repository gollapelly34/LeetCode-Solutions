class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)
        adjlist = [[]*n for i in range(n)]
        for i in range(len(isConnected)):
            for j in range(len(isConnected[0])):
                if isConnected[i][j]==1:
                    adjlist[i].append(j)
                    adjlist[j].append(i)
        visited = [False] * n
        count = 0
        for i in range(n):
            if not visited[i]:
                self.dfs(i,adjlist,visited)
                count+=1
        return count
    def dfs(self,node,adjlist,visited):
        if visited[node] is True:
            return
        visited[node] = True
        for n in adjlist[node]:
            if not visited[n]:
                self.dfs(n,adjlist,visited)














        """
        n = len(isConnected)
        visited=[False]*n
        count = 0
        for i in range(n):
            if(visited[i]==False):  
                count += 1
                visited[i] = True
                q=[]
                q.append(i)
                while(len(q)>0):
                    a=q.pop(0)
                    for j in range(n):
                        if(isConnected[a][j] == 1 and visited[j] == False):
                            q.append(j)
                            visited[j] = True

        return count



"""



        