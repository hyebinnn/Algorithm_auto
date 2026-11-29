def solution(brown, yellow):
    candidates = []
    xy_sum = (brown+4) // 2
    # x + y = xy_sum이 되는 [x,y] 후보군 찾기
    for x in range((xy_sum // 2), xy_sum):
        if x >= xy_sum - x:
            candidates.append((x, xy_sum - x))
        
    for x, y in candidates:
        if brown + yellow == x*y:
            return [x, y]