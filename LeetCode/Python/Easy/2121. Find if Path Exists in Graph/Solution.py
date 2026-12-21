
class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        visited = [False] * n
        adjList = [[] * n for i in range(n)]

        for i in range(len(edges)):
            src = edges[i][0]
            dest = edges[i][1]
            adjList[src].append(dest)
            adjList[dest].append(src)
        return self.path(visited,adjList,destination,source)
        
        

    def path(self,visited,edges,destination,node):
        
        if node == destination:
            return True

        if visited[node]:
            return
        visited[node] = True


        for n in edges[node]:
            if not visited[n]:
                if self.path(visited,edges,destination,n):
                    return True
        return False











        """

        graph = [[] for i in range(n)]

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        q = [source]
        visited = [False] * n
        visited[source] = True

        while len(q) > 0:
            a = q.pop(0)

            if a == destination:
                return True

            for neighbour in graph[a]:
                if visited[neighbour] == False:
                    q.append(neighbour)
                    visited[neighbour] = True

        return False

"""