class Solution:
    # https://leetcode.com/problems/minimum-size-subarray-in-infinite-array/submissions/2207241404
    def minSizeSubarray(self, nums: List[int], target: int) -> int:
        sumn = sum(nums)
        n = len(nums)
        k = target // sumn
        target %= sumn

        if target == 0:
            return k * n

        left = 0
        res = n
        winsum = 0

        for idx in range(n*2):
            winsum += nums[idx%n]
            while left <= idx and winsum > target:
                winsum -= nums[left%n]
                left += 1

            if left >= n:
                break

            if winsum == target:
                res = min(res, idx - left + 1) 
        
        return -1 if res == n else (res + k * n)