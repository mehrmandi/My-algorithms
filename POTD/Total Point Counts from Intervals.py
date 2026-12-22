# Given an integer n representing the number of points numbered from 0 to n - 1 and a 2D array intervals[][], where each intervals[i] = [l, r, count] represents an operation that adds count to every point in the range[l, r](inclusive).

# Initially, the count at each point is 0. Return an array of size n containing the total count at each point after applying all the given operations.

# Difference Array Technique – O(m + n) Time and O(n) Space
def pointCounts(n: int, intervals: list[list[int]]) -> list[int]:
    res = [0] * n
    
    for inter in intervals:
        l = inter[0]
        r = inter[1]
        add = inter[2]
        
        res[l] += add
        
        if r + 1 < n:
            res[r + 1] -= add
            
    for i in range(1, n):
        res[i] += res[i - 1]
        
    return res

n = 5
intervals = [[0, 1, 9], [1, 3, 5], [2, 4, 7]]
print(pointCounts(n, intervals))
