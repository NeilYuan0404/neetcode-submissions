class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        cur = 0
        nxt = 1
        if len(nums) < 2:
            return False

        while nxt < len(nums):
            if nums[cur] == nums[nxt]:
                return True
            nxt += 1
            cur += 1
        
        return False