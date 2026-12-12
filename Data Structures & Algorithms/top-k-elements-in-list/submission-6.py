class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        collect = {}
        for num in nums:
            collect[num] = collect.get(num, 0) + 1
        freq = [[] for _ in range(len(nums) + 1)]
        for n, c in collect.items():
            freq[c].append(n)
        res = []
        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res