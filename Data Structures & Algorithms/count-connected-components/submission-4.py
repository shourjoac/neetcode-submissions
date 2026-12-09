class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        preMap = {i:[] for i in range(n)}
        for n1, n2 in edges:
            preMap[n1].append(n2)
            preMap[n2].append(n1)
        visited = set()
        finalCount = 0
        def dfs(curr):
            visited.add(curr)
            for neigh in preMap[curr]:
                if neigh not in visited:
                    dfs(neigh)
            return
        
        for node in range(n):
            if node not in visited:
                finalCount += 1
                dfs(node)
        return finalCount

        