# Given an integer array arr[], divide its elements into minimum number of subsets such that no subset contains duplicate elements.

# Hashing - O(n) Time and O(n) Space
from collections import Counter

def minSubsets(arr: list[int]) -> int:
    count =Counter(arr)
    
    return max(count.values())

    
arr = [1, 2, 3, 3, 3, 4, 4]
print(minSubsets(arr))
    
    
    
    