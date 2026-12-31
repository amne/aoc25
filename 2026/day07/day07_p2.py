def read_input(file_path):
    with open(file_path, 'r') as file:
        input = [line.strip() for line in file.readlines()]
    return input 

def resolved(item):
    coords = [i for i in item if i[0] == 1]
    if len(coords) > 0:
        return coords[0]
    return None

def find_references(itemName, items):
    deltaRefs = {k:[deltaV for deltaV in v if deltaV[1] == "delta" and deltaV[4] == itemName] for k,v in items.items() if k != itemName}
    betweenRefs = {k:[deltaV for deltaV in v if deltaV[1] == "between" and (deltaV[2] == itemName or deltaV[3] == itemName)] for k,v in items.items() if k!= itemName}
    return {**{k:v for k,v in deltaRefs.items() if len(v)}, **{k:v for k,v in betweenRefs.items() if len(v)}}



def has_placeholder(item):
    placeholder = [i for i in item if i[1] == "placeholder"]
    if len(placeholder) > 0:
        return placeholder[0]
    return None

def reduce_items(items):
    for itemName in items.keys():
        for itemHint in [ih for ih in items[itemName]]:
            if itemHint[1] == "delta":
                for fromItemHint in items[itemHint[4]]:
                    if fromItemHint[1] == "delta":
                        if fromItemHint[4] == itemName:
                            continue
                        items[itemName].add((0, "delta", fromItemHint[2]+itemHint[2], fromItemHint[3]+itemHint[3], fromItemHint[4]))
                        items[fromItemHint[4]].add((0, "delta", -fromItemHint[2]-itemHint[2], -fromItemHint[3]-itemHint[3], itemName))
            if itemHint[1] == "between":
                refsA = find_references(itemHint[2], items)
                for refItem in refsA.keys():
                    if refItem == itemName:
                        continue
                    for refItemHint in refsA[refItem]:
                        if refItemHint[1] == "between":
                            if set([itemHint[2], itemHint[3]]) == set([refItemHint[2], refItemHint[3]]):
                                items[itemName].add((0, "delta", 0, 0, refItem))
                refsB = find_references(itemHint[3], items)
                for refItem in refsB.keys():
                    if refItem == itemName:
                        continue
                    for refItemHint in refsB[refItem]:
                        if refItemHint[1] == "between":
                            if set([itemHint[2], itemHint[3]]) == set([refItemHint[2], refItemHint[3]]):
                                items[itemName].add((0, "delta", 0, 0, refItem))
    for itemName in [k for k in items.keys()]:
        if itemName not in items.keys():
            continue
        for itemHint in [ih for ih in items[itemName]]:
            if itemHint[1] == "between":
                for otherItemHint in [oih for oih in items[itemName] if oih != itemHint]:
                    # if ITEM between (a,b) and (b,c) then a==c
                    if otherItemHint[1] == "between":
                        between1 = set([itemHint[2], itemHint[3]])
                        between2 = set([otherItemHint[2], otherItemHint[3]])
                        # if between1 == between2:
                        #     items[itemName].remove(otherItemHint)
                        if len(between1 - between2) == 1:
                            equivA = list(between1-between2)[0]
                            equivB = list(between2-between1)[0]
                            items[equivA].add((0,"delta",0,0,equivB))
                            items[equivB].add((0,"delta",0,0,equivA))
                # if ITEM between (a,b) and (b,a) then ITEM==a==b
                if itemHint[2] == itemHint[3]:
                    items[itemName].add((0, "delta", 0, 0, itemHint[2]))
                    items[itemName].add((0, "delta", 0, 0, itemHint[3]))
                    items[itemName].remove(itemHint)
                # find delta hints for betweenA and betweenB
                for betweenAhint in items[itemHint[2]]:
                    if betweenAhint[1] != "delta":
                        continue
                    for betweenBhint in items[itemHint[3]]:
                        if betweenBhint[1] != "delta":
                            continue
                        if betweenAhint[2] == betweenBhint[2] and betweenAhint[3] == betweenBhint[3]:
                            # find item with between betweenAhint[4] and betweenBhint[4]
                            refsA = find_references(betweenAhint[4], items)
                            refsB = find_references(betweenBhint[4], items)
                            candidates = set(refsA.keys()).intersection(set(refsB.keys()))
                            for candidate in candidates:
                                items[itemName].add((0, "delta", betweenAhint[2], betweenAhint[3], candidate))
                                items[candidate].add((0, "delta", -betweenAhint[2], -betweenAhint[3], itemName))


            # if a==b then replace b with a everywhere
            if itemHint[1] == "delta" and itemHint[2] == 0 and itemHint[3] == 0:
                if itemHint[4] == itemName:
                    items[itemName].remove(itemHint)
                    continue
                if itemHint[4] == "X":
                    continue
                refItemHints = items[itemHint[4]]
                items[itemName] = set(list(items[itemName]) + list(refItemHints))
                refs = find_references(itemHint[4], items)
                for refItemName in refs.keys():
                    for refItemHint in refs[refItemName]:
                        if refItemHint[1] == "delta":
                            if refItemHint[4] == itemHint[4]:
                                newItemHint = (refItemHint[0], refItemHint[1], refItemHint[2], refItemHint[3], itemName)
                                items[refItemName].remove(refItemHint)
                                if refItemName != itemName:
                                    items[refItemName].add(newItemHint)
                        if refItemHint[1] == "between":
                            if refItemHint[2] == itemHint[4]:
                                newItemHint = (refItemHint[0], refItemHint[1], itemName, refItemHint[3])
                                items[refItemName].remove(refItemHint)
                                items[refItemName].add(newItemHint)
                            elif refItemHint[3] == itemHint[4]:
                                newItemHint = (refItemHint[0], refItemHint[1], refItemHint[2], itemName)
                                items[refItemName].remove(refItemHint)
                                items[refItemName].add(newItemHint)


                # print(f"DEBUG: removing {itemHint[4]} which equals {itemName}")
                items.pop(itemHint[4], None) 
    return items



def parse_input(input):
    # first passes
    # 1. is at
    # Loop 2 and 3 below until all are resolved
    # 2. is X,Y from
    # 3. is between A and B
    # ds: {item: (solved, coordX, coordY)}
    # ds: {item: (not_solved, "delta", deltaX,deltaY, fromItem}
    # ds: {item: {not_solved, "between", itemA, itemB}
    # ds: {item: {not_solved, "placeholder", 0, 0)

    items = {}
    itemNames = set({})
    for i in input:
        split_is_at = i.split(" is at ")
        if len(split_is_at) > 1:
            if split_is_at[0] not in items.keys():
                items[split_is_at[0]] = set([])
            x,y = [int(c) for c in split_is_at[1].split(',')]
            items[split_is_at[0]].add((1, x, y))
            itemNames.add(split_is_at[0])
            continue
        split_is_between = i.split(" is between ")
        if len(split_is_between) > 1:
            if split_is_between[0] not in items.keys():
                items[split_is_between[0]] = set([])
            a,b = split_is_between[1].split(" and ")
            items[split_is_between[0]].add((0, "between", a, b))
            itemNames.add(split_is_between[0])
            itemNames.add(a)
            itemNames.add(b)
            continue
        split_relative = i.split(" is ")
        if len(split_relative) > 1:
            if split_relative[0] not in items.keys():
                items[split_relative[0]] = set([])
            coords,fromItem = split_relative[1].split(" from ")
            if fromItem not in items.keys():
                items[fromItem] = set([])
            deltaX, deltaY = [int(c) for c in coords.split(",")]
            items[split_relative[0]].add((0, "delta", deltaX, deltaY, fromItem))
            items[fromItem].add((0, "delta", -deltaX, -deltaY, split_relative[0]))
            itemNames.add(split_relative[0])
            itemNames.add(fromItem)
    for name in itemNames:
        if name not in items.keys():
            items[name] = set([(0,"placeholder", 0, 0)])








    to_resolve = True
    shovel_is_solved = False
    last_unsolved = 0
    while not shovel_is_solved:
        if resolved(items["X"]):
            break
        # print("============")
        items = reduce_items(items)
        unsolved = [i for i in items.keys() if not resolved(items[i])]
        if last_unsolved == unsolved:
            print("STUCK!!!")
            break
        last_unsolved = unsolved
        placeholders = [i for i in items.keys() if has_placeholder(items[i])]
        # print(f"unsolved: {len(unsolved)}")
        # print(f"has placeholder: {len(placeholders)}")
        # [print(k,v) for k,v in items.items() if list(v)[0] == 2]
        for i in sorted(items.keys()):
            # if has_placeholder(items[i]):
            #     print(f"PH for {i} -> {str(items[i])}")
            # if not resolved(items[i]):
            #     if len(set([x[1] for x in items[i]])) == 2:
            #         print(f"{i} -> {str(items[i])}")
                # print(f"{i} -> {str(items[i])}")
            # if resolved(items[i]) is not None:
            #     continue

            to_resolve = True
            for itemHint in [hint for hint in items[i]]:
                match itemHint[1]:
                    case "placeholder":
                        if len(items[i]) > 1:
                            items[i].remove(itemHint)
                    case "delta":
                        if itemHint[4] not in items.keys():
                            # items[i] = (2, "delta", items[i][2], items[i][3], items[i][4])
                            # items[i] = (2, "delta", items[i][2], items[i][3], items[i][4])
                            raise ValueError(f"oh oh {itemHint[4]} for {i}")
                            continue
                        fromItemCoords = resolved(items[itemHint[4]])
                        # if not resolved(items[i]) and itemHint[2] == 0 and itemHint[3] == 0:
                            # print(f"DEBUG:\n >>> {i}{items[i]}\n >>> {itemHint[4]}{items[itemHint[4]]}")

                        if fromItemCoords is not None:
                            items[i].add((1, fromItemCoords[1] + itemHint[2], fromItemCoords[2] + itemHint[3]))
                    case "between":
                        if itemHint[2] not in items.keys() or itemHint[3] not in items.keys():
                            # items[i] = (2, "between", items[i][2], items[i][3])
                            # items[i] = (2, "between", items[i][2], items[i][3])
                            raise ValueError(f"uh oh {itemHint[2]} or {itemHint[3]} for {i}")
                            continue
                        coordsA = resolved(items[itemHint[2]])
                        coordsB = resolved(items[itemHint[3]])
                        if coordsA is not None and coordsB is not None:
                            # coordsA = [items[items[i][2]][1], items[items[i][2]][2]]
                            # coordsB = [items[items[i][3]][1], items[items[i][3]][2]]
                            items[i].add((1, (coordsA[1] + coordsB[1]) // 2, (coordsA[2] + coordsB[2]) // 2))
                        else:
                            itemCoords = resolved(items[i])
                            if itemCoords is not None:
                                if coordsA is not None:
                                    # resolve triplet
                                    deltaBX = itemCoords[1] - coordsA[1]
                                    deltaBY = itemCoords[2] - coordsA[2]
                                    items[itemHint[3]].add((1, itemCoords[1] + deltaBX, itemCoords[2] + deltaBY))
                                    # print("DEBUG: solved ", i, itemHint[2], itemHint[3])
                                elif coordsB is not None:
                                    deltaAX = coordsB[1] - itemCoords[1]
                                    deltaAY = coordsB[2] - itemCoords[2]
                                    items[itemHint[2]].add((1, itemCoords[1] - deltaAX, itemCoords[2] - deltaAY))
                                    # print("DEBUG: solved ", i, itemHint[2], itemHint[3])


                            


    print("FOUND THEM!!!")
    print("SHOVEL -> ", resolved(items["SHOVEL"]))
    print("X -> ", resolved(items["X"]))
    # [print(k,v) for k,v in items.items() if list(v)[0] == 2]
    # print(items["WTTJT"])




    pass

def find_shovel():
    pass

if __name__ == "__main__":
    file_path = 'input.txt'  # Replace with your actual file path
    # file_path = 'input_test.txt'  # Replace with your actual file path
    input = read_input(file_path)
    parse_input(input)


