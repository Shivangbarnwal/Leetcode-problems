class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total = sum(nums)
        prefix = 0
        n = len(nums)

        best_diff = float('inf')
        best_idx = 0

        for i in range(n):
            prefix += nums[i]
            total -= nums[i]

            left_avg = prefix // (i + 1)

            if i == n - 1:
                right_avg = 0
            else:
                right_avg = total // (n - i - 1)

            diff = abs(left_avg - right_avg)

            if diff < best_diff:
                best_diff = diff
                best_idx = i

        return best_idx