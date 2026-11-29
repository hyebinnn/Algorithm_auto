def solution(k, dungeons):
    answer = 0
    
    def dfs(idx, count, condition):
        nonlocal answer 
        answer = max(answer, count)
        
        for j in range(len(dungeons)):
            need, consume = dungeons[j]
            if condition >= need and not visited[j]:
                condition -= consume
                visited[j] = True
                dfs(j, count+1, condition)
                condition += consume
                visited[j] = False
        
        
    for i in range(len(dungeons)):
        visited = [False] * len(dungeons)
        visited[i] = True
        dfs(i, 1, k-dungeons[i][1])
                
    return answer
        