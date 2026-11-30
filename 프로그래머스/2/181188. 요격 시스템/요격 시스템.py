def solution(targets):
    targets.sort(key = lambda x: (x[0], x[1]))
    visited = [False] * len(targets)
    answer = 0
    
    for i in range(len(targets)):
        start, end = targets[i]
        if not visited[i]:
            for j in range(i, len(targets)):
                s, e = targets[j]
                if s < end:
                    visited[j] = True
                    end = min(end, e)
                else:
                    break
        
            answer += 1
    
    return answer