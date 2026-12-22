class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
    
    
        adj = [[] for i in range(numCourses)]
        for a, b in prerequisites:
            adj[b].append(a)
            
        
        indegree = [0] * len(adj)
        
        for node in adj:
            for n in node:
                indegree[n] += 1
                
        queue = []
        res = []
        
        for node in range(len(indegree)):
            if indegree[node] == 0:
                queue.append(node)
                
        while queue:
            curr = queue.pop(0)
            res.append(curr)
            
            for n in adj[curr]:
                indegree[n] -= 1
                if indegree[n] == 0:
                    queue.append(n)
                    
    
        return len(res) == numCourses


        