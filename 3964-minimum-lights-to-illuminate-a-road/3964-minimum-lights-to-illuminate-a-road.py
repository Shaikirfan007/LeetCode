class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        covered = [False] * n
        active = 0

        for i in range(n):
            active += diff[i]
            covered[i] = active > 0

        count = 0
        i = 0

        while i < n:
            if covered[i]:
                i += 1
                continue

            count += 1
            pos = min(i + 1, n - 1)
            i = pos + 2

        return count