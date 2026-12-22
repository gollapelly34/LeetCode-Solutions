class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:

        v = len(graph)

        adjList = [[] for i in range(len(graph))]
        indegree = [0]*v
        for node in range(v):
            for n in graph[node]:
                adjList[n].append(node)
                indegree[node] += 1

        queue = deque()
        res = []
        for node in range(v):
            if indegree[node] == 0:
                queue.append(node)

        while queue:
            node = queue.popleft()
            res.append(node)
            for n in adjList[node]:
                indegree[n] -= 1

                if indegree[n] == 0:
                    queue.append(n)

        return sorted(res)




        