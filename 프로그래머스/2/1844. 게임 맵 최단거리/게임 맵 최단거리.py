from collections import deque
def solution(maps):
    answer = 0
    
    v = [[0] * len(maps[0]) for _ in range(len(maps))]
    
    def bfs(x,y):
        q = deque()
        q.append((x,y))
        
        v[x][y] = 1
        
        while q:
            x,y  = q.popleft()
            
        
            for dx,dy in (-1,0), (1,0), (0,1), (0,-1):
                nx = dx + x
                ny = dy + y
                
                if (0<=nx<len(maps) and 0<=ny<len(maps[0]) and v[nx][ny] == 0 and maps[nx][ny] == 1):
                    q.append((nx,ny))
                    v[nx][ny] = v[x][y] + 1
    
        return v[-1][-1]
    
    X = bfs(0,0)
    
    if X == 0:
        return -1
    else:
        return X
    