import math

sequence = "roygbv"
"obbvb"
def first_problem(program):
    distance=0
    prev_index = 1
    for i in program:
        cur_index = sequence.index(i)+1
        if prev_index == cur_index:
            distance+=6
        elif prev_index < cur_index:
            distance+=cur_index-prev_index
        else:
            distance+=cur_index-prev_index+6
        prev_index = cur_index

    return distance

def second_problem(program):
    lines=list(program)
    distance = 0
    cur_i = lines.pop(lines.index('r'))
    while len(lines)>0:
        
        if cur_i in lines:
            # if current letter still in list : pop it

            distance += 6
            lines.pop(lines.index(cur_i))
        # else, find furthest letter
        else:
            ecart=6
            while cur_i not in lines :
                ecart-=1
                cur_i = sequence[sequence.index(cur_i)-1]
            lines.pop(lines.index(cur_i))

            distance += ecart

    #why ? why not.
    return distance + 6
    

file = open("2026/data/2026-2.txt")
lines = file.readlines()
test1 = "roygbv"
test2 = "vbgyor"
test3 = "vvvvvv"
test4 = "vrvbvg"
test5 = "groovyyoyo"
test6 = "roygbvroygbvroygbv"
print("TEST1 11 = "+ str(first_problem(test1)))
print("TEST2 30 = "+ str(first_problem(test2)))
print("TEST3 35 = "+ str(first_problem(test3)))
print("TEST4 33 = "+ str(second_problem(test4)))
print("TEST5 55 = "+ str(second_problem(test5)))
print("TEST6 103 = "+ str(second_problem(test6)))

print("TOTAL1="+str(first_problem(lines[0])))
print("TOTAL2="+str(second_problem(lines[0])))