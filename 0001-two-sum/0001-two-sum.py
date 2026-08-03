class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap={}
        for key,val in enumerate(nums):
            diff=target-val
            if diff in hashmap:
                return [hashmap[diff],key]
            hashmap[val]=key
        

        