class Solution(object):
    def friendRequests(self, n, restrictions, requests):
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            px = find(x)
            py = find(y)
            if px != py:
                parent[px] = py

        ans = []

        for u, v in requests:
            pu = find(u)
            pv = find(v)

            valid = True

            if pu != pv:
                for x, y in restrictions:
                    px = find(x)
                    py = find(y)

                    if (px == pu and py == pv) or (px == pv and py == pu):
                        valid = False
                        break

            if valid:
                ans.append(True)
                union(u, v)
            else:
                ans.append(False)

        return ans