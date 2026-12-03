def solution(A):
    return len(set(A)) # turning A into a set will remove non-unique elements. since that's a property of sets, we then return the length, how many elements remain
