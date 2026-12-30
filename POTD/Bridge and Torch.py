# Given an array times[] of positive distinct integers, where times[i] represents the time taken by the i-th person to cross a bridge. There are n people standing on one side of the bridge. They have only one torch, and the bridge cannot be crossed without it.

# The bridge can hold at most two people at a time.
# When two people cross together, they must move at the slower person's pace.
# Their crossing time is the maximum of their individual crossing times.
# The torch must be brought back whenever necessary so that the remaining people can cross the bridge.
# Find the minimum total time required for all people to cross the bridge.

# Note: A larger crossing time indicates a slower person.

# Space Optimized DP - O(n log n) Time and O(1) Space

def minTime(times: list[int]) -> int:
    times.sort()
    n = len(times)

    if n == 1:
        return times[0]
    if n == 2:
        return times[1]
    if n == 3:
        return times[0] + times[1] + times[2]

    # Variables to store the minimum crossing
    # times for the last two calculations
    prev2 = times[1]
    prev1 = times[0] + times[1] + times[2]
    curr = -1

    # Calculate minimum crossing time iteratively
    for i in range(4, n + 1):

        # Case 1: Send two fastest people
        # first and the fastest one returns
        option1 = times[1] + times[0] \
            + times[i - 1] + times[1]

        # Case 2: Send two slowest people first
        # and the second fastest returns
        option2 = times[i - 1] + times[0] \
            + times[i - 2] + times[0]

        # Calculate the minimum crossing
        # time for i people
        curr = min(prev2 + option1, prev2 + option2)

        # Update the values for the
        # next iteration
        prev2 = prev1
        prev1 = curr

    return curr

times = [10, 20, 30]
print(minTime(times))

        
        
    
    
    
    
times = [1, 2, 5, 8]
print(minTime(times))
