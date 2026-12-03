def solution(A):
    A.sort()
    left = 0 # start on the leftmost index
    right = len(A) - 1 # start on the rightmost index
    best = abs(A[left] + A[right]) # use these starting values for an initial best
    while left <= right: # until they both are the same index
        total = A[left] + A[right] # find the new total
        best = min(best, abs(total)) # see if it's closer to 0 than our current best
        if total < 0: # if it's too low, move the left closer to the right,
            left += 1 
        elif total > 0: # if it's too high, move the right closer to the left
            right -= 1
        else:
            return 0  # if it's not too low or high, it's 0, so return 0
    return best