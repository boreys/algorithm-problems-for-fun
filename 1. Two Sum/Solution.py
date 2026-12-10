class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        lookup = {}
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in lookup:
                return [lookup.get(diff), i]
            lookup[nums[i]] = i

        return []

sol = Solution()
print(sol.twoSum([2, 7, 11, 15], 9))
