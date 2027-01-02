class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        vals: set[int] = set()  # static type hints
        for num in nums:
            if num in vals:
                return True
            vals.add(num)
        return False

    def containsDuplicateQuickie(self, nums: list[int]) -> bool:
        return len(set(nums)) != len(nums)


if __name__ == "__main__":
    solution = Solution()
    for fn in (solution.containsDuplicate, solution.containsDuplicateQuickie):
        assert fn([1, 2, 3, 1])
        assert not fn([1, 2, 3, 4])
        assert not fn([])
        assert not fn([5])
        assert fn([7, 7])
        assert fn([-1, 0, -1])
    print("all tests passed")
