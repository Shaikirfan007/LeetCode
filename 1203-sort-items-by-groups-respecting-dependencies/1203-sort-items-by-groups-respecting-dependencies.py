from collections import defaultdict, deque

class Solution:
    def topologicalSort(self, nodes, graph, indegree):
        q = deque()

        for node in nodes:
            if indegree[node] == 0:
                q.append(node)

        result = []

        while q:
            curr = q.popleft()
            result.append(curr)

            for nei in graph[curr]:
                indegree[nei] -= 1

                if indegree[nei] == 0:
                    q.append(nei)

        return result if len(result) == len(nodes) else []

    def sortItems(self, n, m, group, beforeItems):
        
        # Give unique groups to -1 items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        itemGraph = defaultdict(list)
        itemIndegree = [0] * n

        groupGraph = defaultdict(list)
        groupIndegree = [0] * m

        # Build graphs
        for currItem in range(n):
            for prevItem in beforeItems[currItem]:

                itemGraph[prevItem].append(currItem)
                itemIndegree[currItem] += 1

                currGroup = group[currItem]
                prevGroup = group[prevItem]

                if currGroup != prevGroup:
                    groupGraph[prevGroup].append(currGroup)
                    groupIndegree[currGroup] += 1

        itemOrder = self.topologicalSort(
            list(range(n)),
            itemGraph,
            itemIndegree
        )

        if not itemOrder:
            return []

        groupOrder = self.topologicalSort(
            list(range(m)),
            groupGraph,
            groupIndegree
        )

        if not groupOrder:
            return []

        groupToItems = defaultdict(list)

        for item in itemOrder:
            groupToItems[group[item]].append(item)

        answer = []

        for grp in groupOrder:
            answer.extend(groupToItems[grp])

        return answer