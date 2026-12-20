class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre_arr, post_arr = [1] * len(nums), [1] * len(nums)
        pre_product, post_product = 1, 1

        for i in range(len(nums)):
            pre_arr[i] = pre_product
            pre_product *= nums[i]
        
        for i in range(len(nums)-1, -1, -1):
            post_arr[i] = post_product
            post_product *= nums[i]
        
        res = [1] * len(nums)
        for i in range(len(nums)):
            res[i] = pre_arr[i] * post_arr[i]
        
        return res

            
