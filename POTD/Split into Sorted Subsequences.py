# Given an arr[] of integers, partition the array into the minimum number of subsequences such that every subsequence is strictly decreasing. Return the minimum number of subsequences required.

# Note: A subsequence is formed by deleting zero or more elements from the array without changing the relative order of the remaining elements.
# Binary Search - O(n log n) Time and O(n) Space

from bisect import bisect_right

def minDecreasingSub(arr):
    res = []
    
    for num in arr:
        idx = bisect_right(res, num)
        
        if idx == len(res):
            res.append(num)
            
        else:
            res[idx] = num

    return len(res)    
    
    



arr = [5, 5, 5, 5, 1, 2, 2, 2, 2]
print(minDecreasingSub(arr))