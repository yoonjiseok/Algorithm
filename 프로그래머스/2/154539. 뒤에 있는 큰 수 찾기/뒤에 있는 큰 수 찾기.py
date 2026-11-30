def solution(numbers):
    answer = [-1] * len(numbers)
    stack = []  # 아직 뒷 큰수를 찾지 못한 원소들의 '인덱스'를 저장

    for i, num in enumerate(numbers):
        # 현재 숫자(num)가 스택 top에 있는 숫자보다 크다면, 그 숫자의 뒷 큰수는 num이 됨
        while stack and numbers[stack[-1]] < num:
            idx = stack.pop()
            answer[idx] = num
        
        stack.append(i)

    return answer