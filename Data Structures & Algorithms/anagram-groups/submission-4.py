class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = {}

        for i in strs:
            a = "".join(sorted(i))

            if a not in ans:
                ans[a] = []

            ans[a].append(i)

        ans1 = []

        for k, v in ans.items():
            ans1.append(v)

        return ans1