# Last updated: 12/20/2026, 2:20:37 AM
class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        first = strs[0]
        for index, char in enumerate(first):
            for word_index in range(1, len(strs)):
                word = strs[word_index]
                if index >= len(word) or word[index] != char:
                    return first[:index]
        return first