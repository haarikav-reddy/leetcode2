class Solution:
    def myPow(self, x: float, n: int) -> float:

        # Handle negative exponent
        if n < 0:
            x = 1 / x
            n = -n

        result = 1.0

        # Binary Exponentiation
        while n > 0:

            # Multiply result if exponent is odd
            if n % 2 == 1:
                result *= x

            # Square the base
            x *= x

            # Divide exponent by 2
            n //= 2

        return result


# Create Solution object
obj = Solution()

# Example 1
x = 2.00000
n = 10

print("Example 1")
print("Input: x =", x, ", n =", n)
print("Output:", format(obj.myPow(x, n), ".5f"))

# Example 2
x = 2.10000
n = 3

print("\nExample 2")
print("Input: x =", x, ", n =", n)
print("Output:", format(obj.myPow(x, n), ".5f"))

# Example 3
x = 2.00000
n = -2

print("\nExample 3")
print("Input: x =", x, ", n =", n)
print("Output:", format(obj.myPow(x, n), ".5f"))

# Example 4
x = 5.00000
n = 0

print("\nExample 4")
print("Input: x =", x, ", n =", n)
print("Output:", format(obj.myPow(x, n), ".5f"))