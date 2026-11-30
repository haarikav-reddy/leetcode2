class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:

        candidates.sort()
        result = []

        def backtrack(start, remaining, combination):

            # Target sum achieved
            if remaining == 0:
                result.append(combination.copy())
                return

            for i in range(start, len(candidates)):

                # Skip duplicate elements
                if i > start and candidates[i] == candidates[i - 1]:
                    continue

                # Stop if the candidate exceeds the remaining target
                if candidates[i] > remaining:
                    break

                # Choose the current number
                combination.append(candidates[i])

                # Move to the next index to avoid reusing elements
                backtrack(i + 1, remaining - candidates[i], combination)

                # Remove the number and backtrack
                combination.pop()

        backtrack(0, target, [])

        return result


# Create Solution object
obj = Solution()

# Example 1
candidates = [10, 1, 2, 7, 6, 1, 5]
target = 8

print("Example 1")
print("Candidates:", candidates)
print("Target:", target)
print("Output:", obj.combinationSum2(candidates, target))

# Example 2
candidates = [2, 5, 2, 1, 2]
target = 5

print("\nExample 2")
print("Candidates:", candidates)
print("Target:", target)
print("Output:", obj.combinationSum2(candidates, target))

# Example 3
candidates = [2, 4, 6]
target = 1

print("\nExample 3")
print("Candidates:", candidates)
print("Target:", target)
print("Output:", obj.combinationSum2(candidates, target))