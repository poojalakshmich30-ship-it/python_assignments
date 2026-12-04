# Match a complete string using . and *.
# . means any one character. * means zero or more of the previous character.
def matches(s, p):
    dp = [[False] * (len(p) + 1) for _ in range(len(s) + 1)]
    dp[0][0] = True

    # Patterns such as a* or a*b* can match an empty string.
    for j in range(2, len(p) + 1):
        if p[j - 1] == "*":
            dp[0][j] = dp[0][j - 2]

    for i in range(1, len(s) + 1):
        for j in range(1, len(p) + 1):
            if p[j - 1] == "." or p[j - 1] == s[i - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            elif p[j - 1] == "*":
                dp[i][j] = dp[i][j - 2]  # Use previous character zero times.
                previous = p[j - 2]
                if previous == "." or previous == s[i - 1]:
                    dp[i][j] = dp[i][j] or dp[i - 1][j]
    return dp[len(s)][len(p)]

s = input("Enter text: ")
p = input("Enter pattern: ")
print("Match:", matches(s, p))
