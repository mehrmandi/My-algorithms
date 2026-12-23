# Given an array arr[] of positive integers, construct a result array with the lexicographically largest possible permutation and the following conditions.

# Result array is initially empty.
# Process the elements of arr[] from left to right.
# For each processed element of arr[], insert it either at the beginning or at the end of the result array.

# Greedy Front–Back Insertion Strategy – O(n) Time and O(n) Space

from collections import deque

def largestPermutation(arr: list[int]) -> list[int]:
    res = deque()
    n = len(arr)
    res.append(arr[0])
    
    for i in range(1, n):
        if arr[i] >= res[0]:
            res.appendleft(arr[i])
        
        else:
            res.append(arr[i])
            
    return list(res)
        

arr = [1, 2, 3, 4]
print(largestPermutation(arr))
