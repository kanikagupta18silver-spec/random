def equalPairs(grid: list[list[int]]) -> int:
    n = len(grid)
    columns = list(map(list, zip(*grid)))
    op = 0
    for r in grid:
        for c in columns:
            if r == c:
                op += 1
        
    return op
            
            





        