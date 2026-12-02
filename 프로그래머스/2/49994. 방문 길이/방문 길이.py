def solution(dirs):
    A = set()
            
    st = [0,0]
    
    cnt = 0

    for i in dirs:
        
        if i == 'U':
            pr = [st[0] - 1, st[1]]
            
            if pr[0] < -5:
                continue
            else:
                if ((st[0],st[1]), (pr[0],pr[1])) in A:
                    st[0] = pr[0]
                else:
                    A.add(((st[0],st[1]), (pr[0],pr[1])))
                    A.add(((pr[0],pr[1]), (st[0],st[1])))
                    
                    st[0] = pr[0]
                    cnt+=1
        
        if i == 'L':
            pr = [st[0], st[1] - 1]
            
            if pr[1] < -5:
                continue
            else:
                if ((st[0],st[1]), (pr[0],pr[1])) in A:
                    st[1] = pr[1]
                else:
                    A.add(((st[0],st[1]), (pr[0],pr[1])))
                    A.add(((pr[0],pr[1]), (st[0],st[1])))
                    st[1] = pr[1]
                    cnt += 1
        
        if i == 'R':
            pr = [st[0], st[1] + 1]
            
            if pr[1] > 5:
                continue
            else:
                if ((st[0],st[1]), (pr[0],pr[1])) in A:
                    st[1] = pr[1]
                else:
                    A.add(((st[0],st[1]), (pr[0],pr[1])))
                    A.add(((pr[0],pr[1]), (st[0],st[1])))
                    st[1] = pr[1]
                    cnt += 1
        
        if i == 'D':
            pr = [st[0] + 1, st[1]]
            
            if pr[0] > 5:
                continue
            else:
                if ((st[0],st[1]), (pr[0],pr[1])) in A:
                    st[0] = pr[0]
                else:
                    A.add(((st[0],st[1]), (pr[0],pr[1])))
                    A.add(((pr[0],pr[1]), (st[0],st[1])))
                    st[0] = pr[0]
                    cnt+=1
    
    
    
    return cnt