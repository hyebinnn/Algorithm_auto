def solution(n, lost, reserve):
    # 여벌있는 학생 중에 도난 당한 케이스 제외
    real_lost = set(lost) - set(reserve)
    real_reserve = set(reserve) - set(lost)
    total_lost_count = len(real_lost)
    
    
    for l in sorted(real_lost):
        if l-1 in real_reserve:
            total_lost_count -= 1
            real_reserve.remove(l-1)
        elif l+1 in real_reserve:
            total_lost_count -= 1
            real_reserve.remove(l+1)
            
            
    return n - total_lost_count