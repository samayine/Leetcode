class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def next_valid_char(string: str, index: int) -> int:
            backspace = 0
            while index >= 0:
                if string[index] == '#':
                    backspace += 1
                elif backspace > 0:
                    backspace -= 1
                else:
                    break
                index -= 1
            return index

        i, j = len(s) - 1, len(t) - 1
        while i >= 0 or j >= 0:
            i = next_valid_char(s, i)
            j = next_valid_char(t, j)

            char_s = s[i] if i >= 0 else ""
            char_t = t[j] if j >= 0 else ""

            if char_s != char_t:
                return False

            i -= 1
            j -= 1

        return True