# Given an array arr[] representing the heights of n towers and a positive integer k. For each tower, perform exactly one of the following operations exactly once:

# Increase its height by k, or
# Decrease its height by k.
# After performing the operation on every tower, the height of any tower must not become negative.

# Return the minimum possible difference between the heights of the tallest and the shortest towers after modifying all the towers.

# Sorting - O(n log n) Time and O(1) Space

def getMinDiff(arr, k):
    arr.sort()
    n = len(arr)
    res = arr[n - 1] - arr[0]
    
    
    for i in range(1, n):
        if arr[i] - k < 0:
            continue
        min_val = min(arr[0] + k, arr[i] - k)
        max_val = max(arr[n - 1] - k, arr[i - 1] + k)
        res = min(res, max_val - min_val)
        
    return res
    

k = 3
arr = [3, 9, 12, 16, 20]
print(getMinDiff(arr, k))