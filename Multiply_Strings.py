class Solution:
    def multiply(self, num1: str, num2: str) -> str:

        # Handle zero
        if num1 == "0" or num2 == "0":
            return "0"

        m = len(num1)
        n = len(num2)

        result = [0] * (m + n)

        # Multiply each digit
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):

                digit1 = ord(num1[i]) - ord('0')
                digit2 = ord(num2[j]) - ord('0')

                product = digit1 * digit2

                total = product + result[i + j + 1]

                # Store digit and carry
                result[i + j + 1] = total % 10
                result[i + j] += total // 10

        # Convert result into a string
        answer = "".join(str(digit) for digit in result)

        # Remove leading zeros
        return answer.lstrip("0") or "0"


# Create Solution object
obj = Solution()

# Example 1
num1 = "2"
num2 = "3"

print("Example 1")
print("Num1:", num1)
print("Num2:", num2)
print("Output:", obj.multiply(num1, num2))

# Example 2
num1 = "123"
num2 = "456"

print("\nExample 2")
print("Num1:", num1)
print("Num2:", num2)
print("Output:", obj.multiply(num1, num2))

# Example 3
num1 = "0"
num2 = "123"

print("\nExample 3")
print("Num1:", num1)
print("Num2:", num2)
print("Output:", obj.multiply(num1, num2))

# Example 4
num1 = "999"
num2 = "999"

print("\nExample 4")
print("Num1:", num1)
print("Num2:", num2)
print("Output:", obj.multiply(num1, num2))