class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        my_map = {}

        for i in range(len(nums)):
            if target - nums[i] in my_map:
                if i < my_map[target - nums[i]]:
                    return [i, my_map[target - nums[i]]]
                else:
                    return [my_map[target - nums[i]], i]
            else:
                my_map[nums[i]] = i