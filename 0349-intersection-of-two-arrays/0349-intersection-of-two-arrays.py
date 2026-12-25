class Solution(object):
    def intersection(self, nums1, nums2):
        seen = set(nums1)
        ans = []

        for num in nums2:
            if num in seen:
                ans.append(num)
                seen.remove(num)

        return ans