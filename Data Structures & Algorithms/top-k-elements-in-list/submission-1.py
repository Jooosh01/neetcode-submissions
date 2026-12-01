class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for n in nums:
            counts[n] = 1 + counts.get(n, 0)
        numl = len(nums)
        buck  = [[] for i in range((numl+1))]
        for n, c in counts.items():
            buck[c].append(n)
        res = []
        for i in range(len(buck)-1, 0, -1):
            for n in buck[i]:
                res.append(n)
                if len(res) == k:
                    return res

