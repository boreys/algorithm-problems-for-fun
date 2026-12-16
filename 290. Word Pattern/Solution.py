class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        patternlist = list(pattern)
        wordlist = s.split()
        if len(patternlist) != len(wordlist):
            return False

        mapCharToWord = {}
        mapWordToChar = {}

        for i in range(len(patternlist)):
            ch = patternlist[i]
            word = wordlist[i]
            if mapCharToWord.get(ch) and mapCharToWord.get(ch) != word:
                    return False
            else:
                mapCharToWord[ch] = word
            
            if mapWordToChar.get(word) and mapWordToChar.get(word) != ch:
                return False
            else:
                mapWordToChar[word] = ch
        

        return True


sol = Solution()

print(sol.wordPattern("abba", "dog cat cat dog"))  # True
print(sol.wordPattern("abba", "dog cat cat fish"))  # False
print(sol.wordPattern("aaaa", "dog cat cat dog"))  # False