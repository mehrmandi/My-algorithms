# Given an array arr[] of distinct integers, find the minimum number of deques required to arrange the elements in increasing order.

# Process the elements from left to right.
# Each element must be inserted at either the front or the back of any existing deque, or into a new empty deque.
# Once inserted, an element cannot be moved or removed.
# After processing all elements, each deque must contain its elements in increasing order.
# The deques can be arranged in some order such that concatenating them gives the sorted array.

# Sorting and Index Tracking - O(n log n) Time and O(n) Space


def minDeques(arr: list[int]) -> int:
    n = len(arr)
    
    q = []

    for i in range(n):
        q.append((arr[i], i))
    
    q.sort()
    res = 1
    flag = False
    
    for i in range(1,n):
        if q[i][1] > q[i - 1][1]:
            flag = True
        
        elif flag:
            res += 1
            flag = False
     
    return res
            


arr = [3, 6, 0, 9, 5, 4, 10, 7, 12, 1, 24, 13]
print(minDeques(arr))

