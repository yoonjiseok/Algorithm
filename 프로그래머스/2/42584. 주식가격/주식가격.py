def solution(prices):
    answer = []
    
    for i in range(len(prices)):
        if i != len(prices) - 1:
            for j in range(i+1,len(prices)):
                if prices[i] > prices[j]:
                    answer.append(j-i)
                    break
            else:
                answer.append(len(prices) - (i+1))        
        else:
            answer.append(0)
        
    return answer