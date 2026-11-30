class Solution:
    def isMatch(self, s: str, p: str) -> bool:

        m = len(s)
        n = len(p)

        # Create DP table
        dp = [[False] * (n + 1) for _ in range(m + 1)]

        # Empty string matches empty pattern
        dp[0][0] = True

        # Handle patterns containing '*'
        for j in range(1, n + 1):
            if p[j - 1] == '*':
                dp[0][j] = dp[0][j - 1]

        # Fill the DP table
        for i in range(1, m + 1):
            for j in range(1, n + 1):

                # Match a single character
                if p[j - 1] == '?' or p[j - 1] == s[i - 1]:
                    dp[i][j] = dp[i - 1][j - 1]

                # Match zero or more characters
                elif p[j - 1] == '*':
                    dp[i][j] = dp[i][j - 1] or dp[i - 1][j]

        return dp[m][n]


# Create Solution object
obj = Solution()

# Example 1
s = "aa"
p = "a"

print("Example 1")
print("String:", s)
print("Pattern:", p)
print("Output:", obj.isMatch(s, p))

# Example 2
s = "aa"
p = "*"

print("\nExample 2")
print("String:", s)
print("Pattern:", p)
print("Output:", obj.isMatch(s, p))

# Example 3
s = "cb"
p = "?a"

print("\nExample 3")
print("String:", s)
print("Pattern:", p)
print("Output:", obj.isMatch(s, p))

# Example 4
s = "adceb"
p = "*a*b"

print("\nExample 4")
print("String:", s)
print("Pattern:", p)
print("Output:", obj.isMatch(s, p))