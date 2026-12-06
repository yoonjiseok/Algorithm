def solution(land):
    answer = 0

    board = [[0] * (len(land[0])) for _ in range(len(land))]
    
    for i in range(len(land)):
        for j in range(len(land[0])):
            if i == 0:
                board[i][j] = land[i][j]
            
            else:
                for k in range(len(land[0])):
                    if k != j:
                        if board[i][j] < board[i-1][k] + land[i][j]:
                            board[i][j] = board[i-1][k] + land[i][j]
    
    X = board[len(land)-1]
    answer = max(X)
    
    return answer