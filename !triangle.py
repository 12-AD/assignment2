def solution(A):
    A.sort(reverse=True)
    # interate through every index, the reason for the minus 2 is because without that on the last 2 indeces it would be negative index
    for i in range(len(A)-2):
        if A[i] < A[i+1] + A[i+2]:
            return 1
    return 0