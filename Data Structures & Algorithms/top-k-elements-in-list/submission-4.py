class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        for i in nums:
            if i not in freq:
                freq[i] = 1
            else:
                freq[i] += 1

        ans = []

        for key, v in freq.items():
            ans.append([key, v])

        ans.sort(reverse=True, key=lambda x: x[1])

        ans1 = []

        for i in range(k):
            ans1.append(ans[i][0])

        return ans1