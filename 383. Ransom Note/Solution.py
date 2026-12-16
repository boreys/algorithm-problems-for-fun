class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        data = {}
        for ch in magazine:
            counter = data.get(ch, 0) + 1
            data[ch] = counter
        
        for w in ransomNote:
            counter = data.get(w, 0) - 1
            if counter < 0:
                return False
            data[w] = counter
        
        return True


sol = Solution()

print(sol.canConstruct("a", "b"))  # False
print(sol.canConstruct("aa", "ab"))  # False
print(sol.canConstruct("aa", "aaa"))  # True