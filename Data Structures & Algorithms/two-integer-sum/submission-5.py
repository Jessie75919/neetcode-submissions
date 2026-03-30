class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # 2 pointers in forloop to add up, if result == target, i, j , otherwise, []
        # O(N^2)
        # for i in range(len(nums)):
        #     for j in range(len(nums)):
        #         if i == j:
        #             continue
        #         if nums[i] + nums[j] == target:
        #             return [i, j]

        # return []



        # sort nums
        # 1 loops with 2 pointers in start, end position, 
        # if the sum of rusult is greater than target, end - 1, otherwises, start + 1, if result == target, i, j 
        # if the end of loops, result is not match to target, []

        A = []
        for i, num in enumerate(nums):
            A.append([num, i])
            # [[3, 0], [2, 1], [3, 2]]

        A.sort() # [[2, 1], [3, 0], [3, 2]]
        begin = 0
        end = len(nums) - 1
        while begin < end:
            result = A[begin][0] + A[end][0]
            if target == result:
                return [min(A[begin][1], A[end][1]), max(A[begin][1], A[end][1])]

            if target > result:
                begin += 1
            else:
                end -= 1
        
        return []
        