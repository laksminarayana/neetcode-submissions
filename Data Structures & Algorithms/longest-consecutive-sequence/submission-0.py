class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = list(set(nums))
        s.sort()

        count = 1
        ans = 0

        if len(s) == 0:
            return 0

        for i in range(1, len(s)):
            if s[i] == s[i-1] + 1:
                count += 1
            else:
                count = 1

            ans = max(ans, count)

        return max(ans, count)