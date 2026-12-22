from collections import Counter

class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freq = Counter(s)
        counts = sorted(freq.values())

        deletions = 0

        for i in range(max(0, len(counts) - k)):
            deletions += counts[i]

        return deletions