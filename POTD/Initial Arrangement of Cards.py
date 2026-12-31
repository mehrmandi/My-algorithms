# Given n cards numbered from 1 to n, find an initial arrangement of these cards such that the following process removes the cards in the order 1, 2, 3, …, n.

# Do the following for every number k from 1 to n:

# Move the first k cards one at a time. Each time, take the card from the front and place it at the back of the deck.
# After performing these k moves, remove the card at the front of the deck.
# The removed card must be equal to k. If it is, continue to the next value of k. Otherwise, the arrangement is invalid.
# Return the initial arrangement of the cards.

# Note: Exactly one valid arrangement exists for every n.

# Fenwick Tree - O(n log n) Time and O(n) Space

# Find the (rank + 1)-th available position using binary lifting.
def kth(rank, n, LOG, bit):
    pos, rem = 0, rank + 1

    for b in range(LOG, -1, -1):
        np = pos + (1 << b)

        if np <= n and bit[np] < rem:
            pos = np
            rem -= bit[np]

    return pos + 1


def rotation(n: int) -> list[int]:
    bit = [0] * (n + 1)
    ans = [0] * n

    # Initialize the Fenwick Tree with all positions available.
    for i in range(1, n + 1):
        bit[i] += 1
        j = i + (i & -i)
        if j <= n:
            bit[j] += bit[i]

    LOG = 1
    while (1 << LOG) <= n:
        LOG += 1

    s, cur = n, 0

    # Assign cards in the order in which they must be removed.
    for k in range(1, n + 1):

        # Find the position that reaches the front after k rotations.
        r = (cur + k) % s
        p = kth(r, n, LOG, bit)

        ans[p - 1] = k

        # Remove the assigned position from the Fenwick Tree.
        i = p
        while i <= n:
            bit[i] -= 1
            i += i & -i

        s -= 1

        # Update the rank of the new front card.
        if s > 0:
            cur = r % s

    return ans


# Driver Code
if __name__ == "__main__":
    n = 4
    ans = rotation(n)
    print(*ans)
