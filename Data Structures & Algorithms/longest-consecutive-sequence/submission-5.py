class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        m = 0
        #detect beginnings, count only from beginnings
        for n in s:
            if n-1 not in s:
                length = 0
                while n + length in s:
                    length +=1
                    m =  max(m, length)
        return m