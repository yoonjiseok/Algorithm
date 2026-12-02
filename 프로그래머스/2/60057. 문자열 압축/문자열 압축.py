def solution(s):
    answer = len(s)
    
    for i in range(1, len(s)//2 + 1):
        temp = ''
        prev = s[0:i]
        cnt = 0
        
        for j in range(0,len(s) , i):
            temp_s = s[j:j+i]
            
            if temp_s == prev:
                cnt += 1
            else:
                if cnt == 1:
                    temp += prev
                    prev= temp_s
                else:
                    temp += str(cnt) + prev
                    prev = temp_s
                
                cnt = 1
        else:
            if cnt == 1:
                temp += prev
                    
            else:
                temp += str(cnt) + prev
                    
        
        
        if len(temp) < answer:
            answer = len(temp)

        
    
    return answer