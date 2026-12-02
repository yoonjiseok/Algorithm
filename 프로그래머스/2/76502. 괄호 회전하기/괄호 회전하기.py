def solution(s):
    cnt = 0
    pairs = {')': '(', ']': '[', '}': '{'}
    
    for _ in range(len(s)):
        s = s[1:] + s[0] 
        stack = []
        
        for ch in s:
            if ch in '([{':
                stack.append(ch)
            else:
               
                if not stack or stack[-1] != pairs[ch]:
                    break
                stack.pop()
        else:

            if not stack:
                cnt += 1
                
    return cnt