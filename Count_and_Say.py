class Solution:
    def countAndSay(self, n: int) -> str:

        result = "1"

        for _ in range(n - 1):

            current = []
            count = 1

            for i in range(1, len(result)):

                if result[i] == result[i - 1]:
                    count += 1

                else:
                    current.append(str(count))
                    current.append(result[i - 1])
                    count = 1

            # Add the last group
            current.append(str(count))
            current.append(result[-1])

            result = "".join(current)

        return result


# Create Solution object
obj = Solution()

# Example 1
n = 4
print("Example 1")
print("Input:", n)
print("Output:", obj.countAndSay(n))

# Example 2
n = 1
print("\nExample 2")
print("Input:", n)
print("Output:", obj.countAndSay(n))

# Example 3
n = 5
print("\nExample 3")
print("Input:", n)
print("Output:", obj.countAndSay(n))

# Print the first 6 terms
print("\nCount and Say Sequence:")

for n in range(1, 7):
    print("n =", n, ":", obj.countAndSay(n))