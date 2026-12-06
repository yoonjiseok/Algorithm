from collections import deque
def solution(numbers, target):
    answer = 0
    
    def bfs(X):
        q = deque()
        q.append((X,0))
        cnt = 0
        while q:
            x, idx = q.popleft()
            
            if x == target and idx == len(numbers) - 1:
                cnt +=1
            
            if idx < len(numbers) - 1:
                q.append((x + numbers[idx+1], idx+1))
                q.append((x - numbers[idx+1], idx+1))
                
        return cnt
        
    v = [0] * len(numbers)
    
    answer += bfs(numbers[0])
    answer += bfs(-numbers[0])
    
    return answer