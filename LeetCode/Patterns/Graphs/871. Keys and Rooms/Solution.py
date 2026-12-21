class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        #we are using the dfs here
        n = len(rooms)
        visited = [False] * n
        self.dfs(visited,rooms,0)

        for i in range(n):
            if not visited[i]:
                return False
        return True

    def dfs(self,visited,adjList,node):
        if visited[node] is True:
            return
        visited[node]= True
        for key in adjList[node]:
            self.dfs(visited, adjList, key)

           
