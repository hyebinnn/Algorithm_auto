from itertools import permutations

def solution(k, dungeons):
    candidates = permutations(dungeons, len(dungeons))
    answer = 0
    
    for candi in candidates:
        result = 0
        condition = k
        for dun in candi:
            need, consume = dun[0], dun[1]
            if condition >= need:
                condition -= consume
                result += 1
        
        answer = max(result, answer)
        
    return answer