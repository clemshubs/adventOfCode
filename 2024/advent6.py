def parse_lines(lines):
    guard=(0,0)
    height=len(lines)
    width=len(lines[0])

    for i in range(0,height):
        if '^' in lines[i]:
            guard=(i,lines[i].index('^'))
    return guard, height, width

def first_problem(lines):
    guard, height, width = parse_lines(lines)
    cases_visited={}
    direction=(-1,0)
    obstacles=set()
    #up=(-1,0)
    #right=(0,1)
    #down=(1,0)
    #left=(0,-1)
    
    while 0<=guard[0]<height-1 and 0<=guard[1]<width-1:
        #si obstacle, on tourne
        if lines[guard[0]+direction[0]][guard[1]+direction[1]] == '#':
            if direction == (-1,0):
                direction=(0,1)
            elif direction ==(0,1):
                direction = (1,0)
            elif direction == (1,0):
                direction = (0,-1)
            elif direction ==(0,-1):
                direction = (-1,0)

        else:
            guard = (guard[0]+direction[0],guard[1]+direction[1])
        
            if direction == (-1,0):
                looking_for_direction=(0,1)
            elif direction ==(0,1):
                looking_for_direction = (1,0)
            elif direction == (1,0):
                looking_for_direction = (0,-1)
            elif direction ==(0,-1):
                looking_for_direction = (-1,0)

            # on regarde suivant la droite si on trouve une trace existante
            looking_guard=guard
            while 0<=looking_guard[0]<height and 0<=looking_guard[1]<width and lines[looking_guard[0]][looking_guard[1]] != "#":
                try:
                    if looking_for_direction in cases_visited[(looking_guard[0],looking_guard[1])] :
                        obstacles.add((guard[0]+direction[0],guard[1]+direction[1]))
                        break
                        
                except:
                    pass
                looking_guard = (looking_guard[0]+looking_for_direction[0],looking_guard[1]+looking_for_direction[1])
        
            if guard not in cases_visited:
                cases_visited[guard]=[]
            cases_visited[guard].append(direction)
                    
    return len(cases_visited),len(obstacles)


file = open("2024/data/2024-6.txt")
lines = file.readlines()
test1 = ["....#.....",
".........#",
"..........",
"..#.......",
".......#..",
"..........",
".#..^.....",
"........#.",
"#.........",
"......#..."]

print("TEST1 "+ str(first_problem(test1)))


print("TOTAL1 (421 too low)="+str(first_problem(lines)))

