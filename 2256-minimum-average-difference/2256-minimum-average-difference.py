class Solution:
    def minimumAverageDifference(self, nums):
        total_sum = sum(nums)
        prefix_sum = 0

        min_diff = float('inf')
        answer = 0

        n = len(nums)

        for i in range(n):
            prefix_sum += nums[i]

            left_avg = prefix_sum // (i + 1)

            right_sum = total_sum - prefix_sum

            if i == n - 1:
                right_avg = 0
            else:
                right_avg = right_sum // (n - i - 1)

            diff = abs(left_avg - right_avg)

            if diff < min_diff:
                min_diff = diff
                answer = i

        return answer