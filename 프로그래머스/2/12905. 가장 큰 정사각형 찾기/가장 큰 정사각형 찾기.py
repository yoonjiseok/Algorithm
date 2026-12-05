def solution(board):
    answer = 0

    temp = [[0] * (len(board[0])) for _ in range(len(board))]
    
    for i in range(len(board)):
        
        for j in range(len(board[0])):
            
            if board[i][j] ==0:
                continue
                
            if i == 0 or j == 0:
                temp[i][j] += board[i][j]
            else:
                X = temp[i-1][j]
                Y = temp[i][j-1]
                Z = temp[i-1][j-1]
                
                
                temp[i][j] += board[i][j] + min(X,Y,Z)
                
            if answer < temp[i][j]:
                answer = temp[i][j]
            
    

    return answer ** 2