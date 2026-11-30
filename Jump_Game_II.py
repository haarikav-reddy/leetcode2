class Solution:
    def jump(self, nums: list[int]) -> int:

        jumps = 0
        current_end = 0
        farthest = 0

        for i in range(len(nums) - 1):

            # Find the farthest reachable index
            farthest = max(farthest, i + nums[i])

            # Make a jump when the current range ends
            if i == current_end:
                jumps += 1
                current_end = farthest

                # Stop if the last index is reachable
                if current_end >= len(nums) - 1:
                    break

        return jumps


# Create Solution object
obj = Solution()

# Example 1
nums = [2, 3, 1, 1, 4]

print("Example 1")
print("Input:", nums)
print("Output:", obj.jump(nums))

# Example 2
nums = [2, 3, 0, 1, 4]

print("\nExample 2")
print("Input:", nums)
print("Output:", obj.jump(nums))

# Example 3
nums = [1, 1, 1, 1]

print("\nExample 3")
print("Input:", nums)
print("Output:", obj.jump(nums))

# Example 4
nums = [0]

print("\nExample 4")
print("Input:", nums)
print("Output:", obj.jump(nums))