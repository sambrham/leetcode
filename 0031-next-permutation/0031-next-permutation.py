
class Solution(object):
    def nextPermutation(self, nums):
        n = len(nums)
        i = n - 2

        # Find the first decreasing element from right
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1

        # Find the next greater element
        if i >= 0:
            j = n - 1

            while nums[j] <= nums[i]:
                j -= 1

            nums[i], nums[j] = nums[j], nums[i]

        # Reverse the remaining elements
        nums[i + 1:] = reversed(nums[i + 1:])
