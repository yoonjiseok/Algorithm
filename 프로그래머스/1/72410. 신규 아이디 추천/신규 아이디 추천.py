def solution(new_id):
    new_id = new_id.lower()
    
    B = set()
    
    for i in (0,10):
        B.add(str(i))
        
    lower_list = [chr(i) for i in range(97, 123)]
    upper_list = [chr(i) for i in range(65, 91)]
    
    for i in range(len(lower_list)):
        B.add(lower_list[i])
        B.add(upper_list[i])
    
    for i in range(0,10):
        B.add(str(i))
    
    B.add('-')
    B.add('_')
    B.add('.')
    
    for i in new_id:
        if i not in B:
            new_id = new_id.replace(i,'')
    
    
    for i in range(len(new_id)):
        new_id = new_id.replace('..','.')
                
    if new_id[0] == '.':
        new_id = new_id[1:]
    
    if len(new_id) >= 1:
        if new_id[-1] == '.':
            new_id = new_id[:-1]
    
    if new_id == '':
        new_id = 'a'
    
    if len(new_id) >= 16:
        new_id = new_id[:15]
        
        if new_id[-1] == '.':
            new_id = new_id[:-1]
    
    
    while len(new_id) <= 2:
        new_id += new_id[-1]
    
    
    
    
    return new_id