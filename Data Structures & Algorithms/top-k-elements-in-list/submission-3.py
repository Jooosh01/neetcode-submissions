class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        result = []
        buck = [[] for _ in range(len(nums)+1)]
        for n in nums:
            counts[n] = 1 + counts.get(n, 0)
        for n, i in counts.items():
            buck[i].append(n)
        for i in range((len(buck)-1), 0 , -1):
            for n in buck[i]:
                result.append(n)
                if len(result) == k:
                    return result