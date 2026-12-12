class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        my_dict = dict()
        for num in nums:
            my_dict[num] = my_dict.get(num, 0) + 1

        for count in my_dict.values():
            if count > 1:
                return True
        return False
             