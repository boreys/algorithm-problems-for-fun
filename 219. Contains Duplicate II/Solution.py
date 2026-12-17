class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        data = {}
        for i in range(len(nums)):
            if nums[i] in data:
                diff = abs(data.get(nums[i]) - i)
                if diff <= k:
                    return True
            data[nums[i]] = i
        return False

sol = Solution()

print(sol.containsNearbyDuplicate([1, 0, 1, 1], 1))  # True
print(sol.containsNearbyDuplicate([1, 2, 3, 1], 3))  # True
print(sol.containsNearbyDuplicate([1, 2, 3, 1], 2))  # False