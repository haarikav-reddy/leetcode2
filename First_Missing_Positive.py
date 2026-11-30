class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:

        n = len(nums)

        # Place each positive number at its correct index
        for i in range(n):

            while (1 <= nums[i] <= n and
                   nums[nums[i] - 1] != nums[i]):

                correct_index = nums[i] - 1

                # Swap elements
                nums[i], nums[correct_index] = nums[correct_index], nums[i]

        # Find the first missing positive integer
        for i in range(n):

            if nums[i] != i + 1:
                return i + 1

        return n + 1


# Create Solution object
obj = Solution()

# Example 1
nums = [1, 2, 0]

print("Example 1")
print("Input:", nums)
print("Output:", obj.firstMissingPositive(nums))

# Example 2
nums = [3, 4, -1, 1]

print("\nExample 2")
print("Input:", nums)
print("Output:", obj.firstMissingPositive(nums))

# Example 3
nums = [7, 8, 9, 11, 12]

print("\nExample 3")
print("Input:", nums)
print("Output:", obj.firstMissingPositive(nums))

# Example 4
nums = [1, 2, 3, 4, 5]

print("\nExample 4")
print("Input:", nums)
print("Output:", obj.firstMissingPositive(nums))