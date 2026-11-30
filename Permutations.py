class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:

        result = []

        def backtrack(path, used):

            # Complete permutation found
            if len(path) == len(nums):
                result.append(path.copy())
                return

            for i in range(len(nums)):

                # Skip already used elements
                if used[i]:
                    continue

                # Choose the current element
                path.append(nums[i])
                used[i] = True

                # Generate remaining permutations
                backtrack(path, used)

                # Backtrack
                path.pop()
                used[i] = False

        backtrack([], [False] * len(nums))

        return result


# Create Solution object
obj = Solution()

# Example 1
nums = [1, 2, 3]

print("Example 1")
print("Input:", nums)
print("Output:", obj.permute(nums))

# Example 2
nums = [0, 1]

print("\nExample 2")
print("Input:", nums)
print("Output:", obj.permute(nums))

# Example 3
nums = [1]

print("\nExample 3")
print("Input:", nums)
print("Output:", obj.permute(nums))