class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        if len(nums) == 0:
            return 0

        k = 1
        for i in range(1, len(nums)):
            if nums[i] != nums[i-1]:
                nums[k] = nums[i]
                k += 1

        return k


sol = Solution()
nums = [1, 1, 2]
k = sol.removeDuplicates(nums)
print(k)
print(nums[:k])

nums = [0,0,1,1,1,2,2,3,3,4]
k = sol.removeDuplicates(nums)
print(k)
print(nums[:k])