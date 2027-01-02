from collections import Counter


class Solution:
    def isAnagramManual(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        count: dict[str, int] = {}

        for ch in s:
            count[ch] = count.get(ch, 0) + 1

        for ch in t:
            if ch not in count or count[ch] == 0:
                return False
            count[ch] -= 1

        return True

    def isAnagram(self, s: str, t: str) -> bool:
        return Counter(s) == Counter(t)


if __name__ == "__main__":
    solution = Solution()
    for fn in (solution.isAnagramManual, solution.isAnagram):
        assert fn("anagram", "nagaram")
        assert not fn("rat", "car")
        assert fn("", "")
        assert not fn("a", "ab")
    print("all tests passed")
