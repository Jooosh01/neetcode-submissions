class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        out = [0]*len(nums)
        #calc prefix
        pre = 1
        for i in range(len(nums)):
            out[i] = pre
            pre = pre*nums[i]
        #calc postfix
        post = 1
        for i in range(len(nums)-1, -1, -1):
            out[i] = out[i]*post
            post = post*nums[i]
        return out
