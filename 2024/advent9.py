from __future__ import nested_scopes


def first_problem(lines):
    lines = lines[0].strip()
    
    # creer les trous
    list=[]
    compteur=0
    j=0
    for i in range(0,len(lines),2):
        j=int(lines[i])
        for l in range(0,j):
            #list_to_add=str(compteur).split()
            #list+=str(compteur)
            list.append(compteur)
        if  i < len(lines)-1:
            for l in range(0,int(lines[i+1])):
                list.append('.')
        compteur+=1

    # OK

    # remplir les trous
    i=0
    finished=False
    new_list=[]
    while not finished and i < len(list):
        if list[i] =='.':
            last_char = list.pop(-1)
            while last_char == '.':
                last_char = list.pop(-1)
            #print("insert {}".format(last_char))
            if i < len(list):
                new_list.append(last_char)
                i+=1
            else:
                finished=True

        else:
            new_list.append(list[i])
            i+=1

        if len(list) == 0:
            finished=True
    #print(new_list)


    # compter
    result=0
    for i in range(0,len(new_list)):
        result+=int(new_list[i])*i

    return result

def second_problem(lines):
    lines = lines[0].strip()
    
    # creer les trous
    list=[]
    compteur=0
    j=0
    for i in range(0,len(lines),2):
        
        j=int(lines[i])

        list.append((int(lines[i]),compteur))
        if  i < len(lines)-1:
            list.append((int(lines[i+1]),'.'))

        compteur+=1

    # OK
    # remplir les trous
    new_list=list
    print("LIST       {}".format(sum([i[0] for i in list])))
    # on prend à l'envers
    for k in range(len(list)-1,-1,-1):
        # si c'est pas un espace
        if list[k][1] != '.':
            #j'essaye de trouver le premier trou
            for l in range(0,k-1):
                if list[l][1] == '.' and int(list[l][0]) >= int(list[k][0]):
                    
                    new_list.insert(l,new_list.pop(k))
                    new_list.insert(k+1,(new_list[l][0],'.'))
                    if (int(new_list[l+1][0]) - int(new_list[l][0]) ) == 0:
                        new_list.pop(l+1)
                    else:
                        new_list[l+1]=(int(new_list[l+1][0]) - int(new_list[l][0]) ,'.')

                    break


    print("NEW LIST   {}".format(sum([i[0] for i in new_list])))

    newer_list=[]
    for content in new_list:
        for _ in range(0,int(content[0])):
            newer_list.append(content[1])

    print("NEWER LIST {}".format(len(newer_list)))

    # compter
    result=0
    for i in range(0,len(newer_list)):
        if newer_list[i] != '.':
            result+=int(newer_list[i])*i
            if result > 6304560000000:
                print("{} {} {}".format(int(newer_list[i]),i, result))

    return result


file = open("2024/data/2024-9.txt")
lines = file.readlines()
test1 = ["2333133121414131402"]

print("TEST1 {}\n".format(1928 == first_problem(test1)))
print("TEST2 {} OK ? {}\n".format(second_problem(test1), 2858 == second_problem(test1)))

# ..84661230740
# ..89277257350
# 6283665299144
# GOOD IS 6283404590840

print("TOTAL1 = {}".format(first_problem(lines)))

#too high 6304576712958
# GOOD IS 6304576012713
# 700245
print("TOTAL1 = {}".format(second_problem(lines)))

