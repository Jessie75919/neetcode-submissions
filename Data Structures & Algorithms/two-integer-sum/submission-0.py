class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # 2 pointers in forloop to add up, if result == target, True, otherwise, False
        # O(N^2)
        for i in range(len(nums)):
            for j in range(len(nums)):
                if i == j:
                    continue
                if nums[i] + nums[j] == target:
                    return [i, j]

        return []



        # sort nums
        # 1 loops with 2 pointers in start, end position, 
        # if the sum of rusult is greater than target, end - 1, otherwises, start + 1, if result == target, True
        # if the end of loops, result is not match to target, False 
        