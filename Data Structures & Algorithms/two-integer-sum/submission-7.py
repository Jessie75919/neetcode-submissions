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


        begin = 0
        end = len(nums) - 1
        while begin < end:
            result = nums[begin] + nums[end]
            if target == result:
            
                return [begin, end]
            if target > result:
                begin += 1
            else:
                end -= 1


        # sort nums
        # 1 loops with 2 pointers in start, end position, 
        # if the sum of rusult is greater than target, end - 1, otherwises, start + 1, if result == target, i, j 
        # if the end of loops, result is not match to target, []

        # 使用 A 儲存原始指標，是爲了確保再重新排序後，指標位置不正確的狀況，
        # nums = [3, 2, 3], taret = 5
        A = []
        for i, num in enumerate(nums):
            A.append([num, i])
            # [[3, 0], [2, 1], [3, 2]], 

        A.sort() # [[2, 1], [3, 0], [3, 2]]
        # 例如上述的 [3,2,3]，第一個 3 排序後會變成 idx 會變成 1，而非 0
        begin = 0
        end = len(nums) - 1
        while begin < end:
            result = A[begin][0] + A[end][0]
            if target == result:
                # 使用 min 是爲了確保較小的指標一定要在陣列的第一個位置， max 爲了較大的指標一定要在後面的位置
                # mix([2, 1], [3, 0]) -> 0, max([2, 1], [3, 0]) -> 1
                return [min(A[begin][1], A[end][1]), max(A[begin][1], A[end][1])]
            if target > result:
                begin += 1
            else:
                end -= 1
        
        return []
        