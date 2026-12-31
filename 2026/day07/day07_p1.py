def read_input(file_path):
    with open(file_path, 'r') as file:
        input = [line.strip() for line in file.readlines()]
    return input 

def parse_input(input):
    # first passes
    # 1. is at
    # Loop 2 and 3 below until all are resolved
    # 2. is X,Y from
    # 3. is between A and B
    # ds: {item: (solved, coordX, coordY)}
    # ds: {item: (not_solved, "delta", deltaX,deltaY, fromItem}
    # ds: {item: {not_solved, "between", itemA, itemB}

    items = {}
    for i in input:
        split_is_at = i.split(" is at ")
        if len(split_is_at) > 1:
            x,y = [int(c) for c in split_is_at[1].split(',')]
            items[split_is_at[0]] = (1, x, y)
            continue
        split_is_between = i.split(" is between ")
        if len(split_is_between) > 1:
            a,b = split_is_between[1].split(" and ")
            items[split_is_between[0]] = (0, "between", a, b)
            continue
        split_relative = i.split(" is ")
        if len(split_relative) > 1:
            coords,fromItem = split_relative[1].split(" from ")
            deltaX, deltaY = [int(c) for c in coords.split(",")]
            items[split_relative[0]] = (0, "delta", deltaX, deltaY, fromItem)
    to_resolve = True
    while to_resolve:
        to_resolve = False
        for i in items.keys():
            if items[i][0]:
                continue
            to_resolve = True
            match items[i][1]:
                case "delta":
                    if items[i][4] not in items.keys():
                        items[i] = (1, 0, 0)
                        # items.pop(i, None)
                        continue
                    if items[items[i][4]][0]:
                        items[i] = (1, items[items[i][4]][1] + items[i][2], items[items[i][4]][2] + items[i][3])
                case "between":
                    if items[i][2] not in items.keys() or items[i][3] not in items.keys():
                        items[i] = (1, 0, 0)
                        continue
                    if items[items[i][2]][0] and items[items[i][3]][0]:
                        coordsA = [items[items[i][2]][1], items[items[i][2]][2]]
                        coordsB = [items[items[i][3]][1], items[items[i][3]][2]]
                        items[i] = (1, (coordsA[0] + coordsB[0]) // 2, (coordsA[1] + coordsB[1]) // 2)




    # [print(k,v) for k,v in items.items()]
    print(items["SHOVEL"])
    print(items["WTTJT"])




    pass

def find_shovel():
    pass

if __name__ == "__main__":
    file_path = 'input.txt'  # Replace with your actual file path
    # file_path = 'input_test.txt'  # Replace with your actual file path
    input = read_input(file_path)
    parse_input(input)


