class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        matched = 0
        n = len(s)

        for word in words:
            for ch in word:
                if matched >= n or s[matched] != ch:
                    return False
                matched += 1

            if matched == n:
                return True

        return False