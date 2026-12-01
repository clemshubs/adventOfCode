import math

def make_two_lists(lines):
# on cree les deux listes
    left=[]
    right=[]
    
    for line in lines:
        left.append(int(line.split("   ")[0]))
        right.append(int(line.split("   ")[1]))
    return left,right

def first_problem(lines):
    IDs={}
    for line in lines:
        if line in IDs:
            IDs[line] = IDs[line] + 1
        else:
            IDs[line] = 1

    sorted_IDs = dict(sorted(IDs.items(), key=lambda item: item[1]))
    #print(list(sorted_IDs.keys()))
    print(list(sorted_IDs.keys())[-3:])
    res=1
    for num in list(sorted_IDs.keys())[-3:]:
        res=res*int(num)
    return res


def second_problem(lines):
    IDs={}
    for line in lines:
        if line in IDs:
            IDs[line] = IDs[line] + 1
        else:
            IDs[line] = 1

    sorted_IDs = dict(sorted(IDs.items(), key=lambda item: item[1]))
    #print(list(sorted_IDs.keys()))
    print(list(sorted_IDs.keys())[0:3])
    res=1
    for num in list(sorted_IDs.keys())[0:3]:
        res=res*int(num)
    return res

file = open("2026/data/2026-1.txt")
lines = file.readlines()
test1 = [
'57',
'57',
'55',
'57',
'76',
'78',
'57',
'45',
'43',
'78',
'43',
'76',
'43',
'78',
'57',
'45',
'57',
'76',
'43',
'43',
'76'
]
print("TEST1 "+ str("186276 == " + str(first_problem(test1))))
print("TEST2 "+ str(193050 == second_problem(test1)))


print("TOTAL1="+str(first_problem(lines)))
print("TOTAL2="+str(second_problem(lines)))