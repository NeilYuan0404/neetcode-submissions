class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashset = set(nums)

        res = 0
        for num in hashset:
            if num - 1 not in hashset:
                cur_len = 1
                cur_num = num
                while cur_num + 1 in hashset:
                    cur_len += 1
                    cur_num += 1
                if cur_len > res:
                    res = cur_len
        return res