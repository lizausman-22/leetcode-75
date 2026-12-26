class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        result = []
        prefix = 1

        for num in nums:
            result.append(prefix)
            prefix *= num

        suffix = 1

        for i in range(len(nums) - 1, -1, -1):
            result[i] *= suffix
            suffix *= nums[i]

        return result
        