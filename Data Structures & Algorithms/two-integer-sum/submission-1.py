class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # 2 pointers in forloop to add up, if result == target, i, j , otherwise, []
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
        # if the sum of rusult is greater than target, end - 1, otherwises, start + 1, if result == target, i, j 
        # if the end of loops, result is not match to target, []

        nums.sort()
        begin = 0
        end = len(nums) - 1
        while begin != end:
            result = sum(nums[begin],nums[end])
            if target == result:
                return [begin, end]
            if target > result:
                begin += 1
            else:
                end -= 1
        
        return []
        