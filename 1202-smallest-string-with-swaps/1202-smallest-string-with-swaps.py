from collections import defaultdict

class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        graph = defaultdict(list)

        for a, b in pairs:
            graph[a].append(b)
            graph[b].append(a)

        visited = set()
        res = list(s)

        for i in range(len(s)):
            if i not in visited:

                stack = [i]
                component = []

                while stack:
                    node = stack.pop()

                    if node in visited:
                        continue

                    visited.add(node)
                    component.append(node)

                    for nei in graph[node]:
                        if nei not in visited:
                            stack.append(nei)

                chars = sorted(res[idx] for idx in component)
                component.sort()

                for idx, ch in zip(component, chars):
                    res[idx] = ch

        return "".join(res)