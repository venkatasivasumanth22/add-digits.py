class Solution:
    def addDigits(self, num):
        if num == 0:
            return 0
        return 1 + (num - 1) % 9


if __name__ == "__main__":
    s = Solution()
    print(s.addDigits(38))  # Output: 2
    print(s.addDigits(0))   # Output: 0
