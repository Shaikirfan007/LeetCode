from collections import defaultdict

class Solution(object):
    def validArrangement(self, pairs):
        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)

        for u, v in pairs:
            graph[u].append(v)
            outdegree[u] += 1
            indegree[v] += 1

        start = pairs[0][0]

        for node in outdegree:
            if outdegree[node] - indegree[node] == 1:
                start = node
                break

        path = []

        def dfs(node):
            while graph[node]:
                nxt = graph[node].pop()
                dfs(nxt)
            path.append(node)

        dfs(start)
        path.reverse()

        ans = []
        for i in range(len(path) - 1):
            ans.append([path[i], path[i + 1]])

        return ans