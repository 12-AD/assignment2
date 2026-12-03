def solution(A):
    A = [abs(x) for x in A] # list comprehension loop to make every value in x it's abs. 
    return len(set(A)) # very similar to problem 1, get rid of repeated element by turning it into a set since sets dont have repeated elements