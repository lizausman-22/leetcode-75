class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        set1 = set(nums1)
        set2 = set(nums2)

        difference1 = set1 - set2
        difference2 = set2 - set1

        answer = [list(difference1), list(difference2)]

        return answer