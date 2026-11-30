class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:

        nums = sorted(nums)
        result = []
        used = [False] * len(nums)

        def backtrack(path):

            # Complete permutation found
            if len(path) == len(nums):
                result.append(path.copy())
                return

            for i in range(len(nums)):

                # Skip already used elements
                if used[i]:
                    continue

                # Skip duplicate permutations
                if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                    continue

                # Choose the current element
                path.append(nums[i])
                used[i] = True

                # Generate remaining permutations
                backtrack(path)

                # Backtrack
                path.pop()
                used[i] = False

        backtrack([])

        return result


# Create Solution object
obj = Solution()

# Example 1
nums = [1, 1, 2]

print("Example 1")
print("Input:", nums)
print("Output:", obj.permuteUnique(nums))

# Example 2
nums = [1, 2, 3]

print("\nExample 2")
print("Input:", nums)
print("Output:", obj.permuteUnique(nums))

# Example 3
nums = [2, 2, 2]

print("\nExample 3")
print("Input:", nums)
print("Output:", obj.permuteUnique(nums))

# Example 4
nums = [1]

print("\nExample 4")
print("Input:", nums)
print("Output:", obj.permuteUnique(nums))