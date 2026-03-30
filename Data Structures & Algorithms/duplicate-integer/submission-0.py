class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # force approach, use 2 forloops to check -> O(N^2)
        
        # for i in range(0, len(nums)):
        #     for j in range(i+1, len(nums)):
        #         if nums[i] == nums[j]:
        #             return True
        
        # return False


        # sort array -> O(NlogN), 1 forloop to check -> O(N)
        # nums.sort()

        # for i in range(0, len(nums) - 1):
        #     if nums[i] == nums[i+1]:
        #         return True

        # return False

        # hash Set -> O(N)
        exist = set()
        for num in nums:
            if num in exist:
                return True
            else:
                exist.add(num)

        return False

        