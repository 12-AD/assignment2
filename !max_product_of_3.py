def solution(A):
    A.sort(reverse=True)
    
    # sort it largest to biggest and first calculate the product of the 3 largest numbers
    # we then also calculate the product of the largest number times the 2 smallest numbers, the reason for that is because those 2 smallest numbers could be very large negative numbers, which when multiplied together become positive
    # we then take the the max and return it
    
    x = max(
        A[0]* A[1]* A[2],
        A[0]* A[-1]* A[-2]
    )
    return x