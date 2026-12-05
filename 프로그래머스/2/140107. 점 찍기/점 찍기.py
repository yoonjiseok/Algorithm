import math
def solution(k, d):
    
    D = d**2
    
    answer = 0
    
    for x in range(0, d + 1, k):
        max_y = math.isqrt(D - x ** 2)
        answer += (max_y // k) + 1
        
        
    return answer