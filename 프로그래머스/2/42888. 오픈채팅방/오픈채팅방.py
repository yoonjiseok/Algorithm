def solution(record):
    answer = []
    name = {}
    
    for i in record:
        M =  i.split(' ')
        X = M[0]
        Y = M[1]
        
        if X != 'Leave':
            Z = M[2]
        
        
        if X == 'Enter':
            name[Y] = Z
        if X == 'Change':
            name[Y] = Z
    
    for i in record:
        M =  i.split(' ')
        X = M[0]
        Y = M[1]
        
        if X == 'Enter':
        
            answer.append(name[Y] + '님이 들어왔습니다.')
        if X == 'Leave':
            
            answer.append(name[Y] + '님이 나갔습니다.')
            
        
    
    return answer