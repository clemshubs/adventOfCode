def parse_lines(lines):
    pages={
    }
    pages_after={}
    orders=[]

    are_pages=True
    for line_raw in lines:
        line = line_raw.strip()
        if line=="":
            are_pages=False
        elif are_pages:
            if line.split('|')[0] not in pages:
                pages[line.split('|')[0]]=[]
            pages[line.split('|')[0]].append(line.split('|')[1])
            if line.split('|')[1] not in pages_after:
                pages_after[line.split('|')[1]]=[]
            pages_after[line.split('|')[1]].append(line.split('|')[0])
        elif not are_pages:
            orders.append(line.split(","))
    return pages, pages_after, orders

def correct_order(order,pages,pages_after):
    print("CORRECTION for {}".format(order))
    incorrect=None
    for i in range(0,len(order)-1):
        #verifier ceux d'avant 
        
        #et ceux d'après
        for j in range(i+1,len(order)):
            if order[i] not in pages:
                print("{} not in pages".format(order[i] ))
                incorrect=i
                break
            elif order[j] in pages[order[i]]:
                pass
            else:
                print("{} not in {}".format(order[j] , pages[order[i]]))
                print("Order {} incorrect with {}! 2".format(order,order[i]))
                incorrect=i
                break
        if incorrect != None:
            break
        
    print("{} was not correct".format(order[incorrect]))
    value = order.pop(incorrect)
    new_order=[]
    i=incorrect
    for k in range(0,len(order)):
        new_order=order.copy()
        new_order.insert(k, value)
        for j in range(0,len(new_order)):
            if new_order[i] not in pages:
                print("{} not in pages".format(new_order[i] ))
                break
            elif new_order[j] in pages[new_order[i]]:
                pass
            else:
                print("{} not in {}".format(new_order[j] , pages[new_order[i]]))
                print("Order {} incorrect with {}! 2".format(new_order,new_order[i]))
                break
        break

    return new_order

def first_problem(lines):
    pages, pages_after, orders = parse_lines(lines)
    print("")
    sum_of_middles=0
    sum_of_corrections=0
    for order in orders:
        is_order_correct=True
        # pour chaque nombre
        for i in range(0,len(order)-1):
            #verifier ceux d'avant 
            
            #et ceux d'après
            for j in range(i+1,len(order)):
                if order[i] not in pages:
                    #print("{} not in pages".format(order[i] ))
                    is_order_correct=False
                elif order[j] in pages[order[i]]:
                    pass
                else:
                    #print("{} not in {}".format(order[j] , pages[order[i]]))
                    is_order_correct=False
                    break



        if is_order_correct:
            print("Order {} correct ! Adding {}".format(order,order[int(len(order)/2)]))
            sum_of_middles+= int(order[int(len(order)/2)])
        else:
            correction = correct_order(order,pages,pages_after)
            print("Order {} correct ! Adding {}".format(correction,correction[int(len(correction)/2)]))

            sum_of_corrections+=int(correction[int(len(correction)/2)])



    return sum_of_middles, sum_of_corrections



file = open("2024/data/2024-5.txt")
lines = file.readlines()
test1 = ["47|53",
"97|13",
"97|61",
"97|47",
"75|29",
"61|13",
"75|53",
"29|13",
"97|29",
"53|29",
"61|53",
"97|53",
"61|29",
"47|13",
"75|47",
"97|75",
"47|61",
"75|61",
"47|29",
"75|13",
"53|13",
"",
"75,47,61,53,29",
"97,61,53,29,13",
"75,29,13",
"75,97,47,61,53",
"61,13,29",
"97,13,75,29,47"]

print("TEST1 "+ str(first_problem(test1)))


#print("TOTAL1="+str(first_problem(lines)))

