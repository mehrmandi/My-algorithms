# Given three integers n, l and r, construct the lexicographically largest bitonic sequence of length n such that every element lies within the range [l, r] (inclusive).

# A bitonic sequence is a sequence that first strictly increases and then strictly decreases, with exactly one peak element.
# Both the strictly increasing and strictly decreasing parts must contain at least two elements each, including the common peak element.
# If no such sequence can be constructed, return [-1].

# Greedy Observation - O(n) Time and O(1) Auxiliary Space


def bitonicArray(n, l, r):
    if n < 3 or n > 2 * (r - l) + 1:
        return [-1]

    left = max(1, n - 1 - (r - l))
    right = n - 1 - left

    return list(range(r - left, r + 1)) + list(range(r - 1, r - 1 - right, -1))


n = 5
l = 3
r = 10
print(bitonicArray(n, l, r))
