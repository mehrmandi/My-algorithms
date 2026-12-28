# Given an integer array arr[], find the sum of the ranges of all possible non-empty subarrays.

# The range of a subarray is defined as the difference between its maximum and minimum elements(i.e., maximum - minimum).

# Note: The sum of all subarray ranges is guaranteed to fit in a 32-bit signed integer.

# Monotonic Stacks - O(n) Time and O(n) Space

def subarrayRanges(arr: list[int]) -> int:
    n = len(arr)
    leftMin = [0] * n
    rightMin = [0] * n
    leftMax = [0] * n
    rightMax = [0] * n
    st = []

    # previous Smaller Element (leftMin)
    for i in range(n):
        print(i, st)
        while st and arr[st[-1]] > arr[i]:
            st.pop()
        leftMin[i] = i + 1 if not st else i - st[-1]
        print(st, leftMin)
        st.append(i)
        


    st.clear()

    # next Smaller Element (rightMin)
    for i in range(n - 1, -1, -1):
        while st and arr[st[-1]] >= arr[i]:
            st.pop()
        rightMin[i] = n - i if not st else st[-1] - i
        st.append(i)

    st.clear()

    # previous Greater Element (leftMax)
    for i in range(n):
        while st and arr[st[-1]] < arr[i]:
            st.pop()
        leftMax[i] = i + 1 if not st else i - st[-1]
        st.append(i)

    st.clear()

    # next Greater Element (rightMax)
    for i in range(n - 1, -1, -1):
        while st and arr[st[-1]] <= arr[i]:
            st.pop()
        rightMax[i] = n - i if not st else st[-1] - i
        st.append(i)

    # calculate total contribution
    totalSum = 0
    for i in range(n):
        maxContri = leftMax[i] * rightMax[i] * arr[i]
        minContri = leftMin[i] * rightMin[i] * arr[i]
        totalSum += (maxContri - minContri)

    return totalSum
        

arr = [-32, 0, -2, 72]
print(subarrayRanges(arr))
