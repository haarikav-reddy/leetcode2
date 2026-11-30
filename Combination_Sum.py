class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:

        result = []

        def backtrack(start, remaining, combination):

            # Target sum achieved
            if remaining == 0:
                result.append(combination.copy())
                return

            # Target exceeded
            if remaining < 0:
                return

            for i in range(start, len(candidates)):

                # Choose the current number
                combination.append(candidates[i])

                # Allow the same number to be used again
                backtrack(i, remaining - candidates[i], combination)

                # Remove the number and backtrack
                combination.pop()

        backtrack(0, target, [])

        return result


# Create Solution object
obj = Solution()

# Example 1
candidates = [2, 3, 6, 7]
target = 7

print("Example 1")
print("Candidates:", candidates)
print("Target:", target)
print("Output:", obj.combinationSum(candidates, target))

# Example 2
candidates = [2, 3, 5]
target = 8

print("\nExample 2")
print("Candidates:", candidates)
print("Target:", target)
print("Output:", obj.combinationSum(candidates, target))

# Example 3
candidates = [2]
target = 1

print("\nExample 3")
print("Candidates:", candidates)
print("Target:", target)
print("Output:", obj.combinationSum(candidates, target))