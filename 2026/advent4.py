
def first_problem(lines):
    map=[]
    for in_line in lines:
        map.append(in_line.strip('\n'))
    max_col = len(map[0])
    max_lines = len(map)
    number=0
    line_num = 0

    for line in map:
        col_num = 0        
        for i in line:
            if i == '.':
                pass
            else:
                try:
                    for j in range(col_num+1,len(line)):
                        if map[line_num][j] == "#":
                            side = j-col_num
            
                            if map[line_num+side][j] == "#" and map[line_num+side][col_num] == "#":
                                number+=1
                                #print("NEW SQuARE" + str(line_num)+","+str(col_num)+", taille "+str(side))

                except IndexError:
                    pass
                    
            col_num +=1
        line_num +=1
    return number

file = open("2026/data/2026-4.txt")
lines = file.readlines()
test1 = [
    
"rgbrgbrgbr",
"?rv",
"o??v???y",
"??bg?v??",
"??b?????",
"???"
]
test2 = [

'#...#',
'.....',
'..#.#',
'.....',
'#.#.#']
test3 = [
'#...#..',
'.......',
'..#...#',
'.......',
'#...#..',
'.......',
'..#...#'

]
test4 = [
".##..",
".##.#",
".....",
"#.##.",
"..##."
]
test5 = [
"#.#.#",
".....",
"#.#.#",
".....",
"#.#.#"
]
test6 = [
"#####",
"#####",
"#####",
"#####",
"#####"]

print("TEST1 2 = "+ str(first_problem(test1)))
print("TEST2 2 = "+ str(first_problem(test2)))
print("TEST3 2 = "+ str(first_problem(test3)))
print("TEST4 2 = "+ str(first_problem(test4)))
print("TEST5 5 = "+ str(first_problem(test5)))
print("TEST6 30 = "+ str(first_problem(test6)))
print("TOTAL1="+str(first_problem(lines)))


#faut faire les losanges
def second_problem(lines):
    map=[]
    for in_line in lines:
        map.append(in_line.strip('\n'))
    max_col = len(map[0])
    max_lines = len(map)
    number=0
    line_num = 0

    for line in map:
        col_num = 0        
        for i in line:
            if i == '.':
                pass
            else:
                #pour les carres
                try:
                    for j in range(col_num+1,len(line)):
                        if map[line_num][j] == "#":
                            side = j-col_num
            
                            if map[line_num+side][j] == "#" and map[line_num+side][col_num] == "#":
                                number+=1
                                print("NEW SQuARE" + str(line_num)+","+str(col_num)+", taille "+str(side))

                except IndexError:
                    pass
                #pour les losanges
                j=0
                for l in range(line_num+1,max_lines):
                    for j in range(col_num+1, len(line)):
                        if map[l][j] == "#":
                            vector = (l-line_num,j-col_num)
                            try:
                                if map[l+vector[1]][j-vector[0]] == "#" and map[l+vector[1]-vector[0]][j-vector[0]-vector[1]] == "#":
                                    number+=1
                                    print("NEW LOSANGE" + str(line_num)+","+str(col_num)+", taille "+str(vector))

                            except IndexError:
                                pass   
            col_num +=1
        line_num +=1
    return number
    



test7=[
"#..#..#",
".......",
".......",
"#..#..#",
".......",
".......",
"#..#..#",
]
test8=[
"..#....",
"....#..",
".#....#",
"...#...",
"#....#.",
"..#....",
"....#.."
]
test9=[
    "#######",
    "#######",
    "#######",
    "#######",
    "#######",
    "#######",
    "#######"
    
]
print("TEST7 6 = "+ str(second_problem(test7)))
print("TEST8 6 = "+ str(second_problem(test8)))
print("TEST9 196 = "+ str(second_problem(test9)))

