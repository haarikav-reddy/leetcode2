class Solution:
    def trap(self, height: list[int]) -> int:

        left = 0
        right = len(height) - 1

        left_max = 0
        right_max = 0
        water = 0

        while left < right:

            if height[left] < height[right]:

                if height[left] >= left_max:
                    left_max = height[left]
                else:
                    water += left_max - height[left]

                left += 1

            else:

                if height[right] >= right_max:
                    right_max = height[right]
                else:
                    water += right_max - height[right]

                right -= 1

        return water


# Create Solution object
obj = Solution()

# Example 1
height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]

print("Example 1")
print("Input:", height)
print("Output:", obj.trap(height))

# Example 2
height = [4, 2, 0, 3, 2, 5]

print("\nExample 2")
print("Input:", height)
print("Output:", obj.trap(height))

# Example 3
height = [1, 2, 3, 4, 5]

print("\nExample 3")
print("Input:", height)
print("Output:", obj.trap(height))

# Example 4
height = [3, 0, 3]

print("\nExample 4")
print("Input:", height)
print("Output:", obj.trap(height))