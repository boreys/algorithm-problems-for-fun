class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        data = {}
        for i in range(len(s)):
            if data.get(s[i]):
                data[s[i]] += 1
            else:
                data[s[i]] = 1

        for i in range(len(t)):
            if data.get(t[i]):
                data[t[i]] -= 1

        for k,v in data.items():
            if v > 0:
                return False

        return True

sol = Solution()
print(sol.isAnagram("anagram", "nagaram"))  # True

print(sol.isAnagram("rat", "car"))  # False