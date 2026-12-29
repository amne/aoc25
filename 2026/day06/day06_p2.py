def read_input(file_path):
    with open(file_path, 'r') as file:
        input = [line.strip() for line in file.readlines()]
    return input 

def parse_input(input):
    edges = set([])
    for l in input:
        light, connections = l.split('-')
        for c in connections.split(','):
            edges.add((int(light), int(c)))
    return edges


def find_middle(connections):
    # find lights with only 2 connections
    light_connections_map = {}
    for e in connections:
        if e[0] not in light_connections_map.keys():
            light_connections_map[e[0]] = set([])
        if e[1] not in light_connections_map.keys():
            light_connections_map[e[1]] = set([])
        light_connections_map[e[0]].add(e[1])
        light_connections_map[e[1]].add(e[0])
    # print(light_connections_map)
    grid_size = int(len(light_connections_map.keys())**(1/2))
    lightgrid = [[-1 for _ in range(grid_size)] for _ in range(grid_size)]
    layer_num = 0
    next_corners = None
    corner_order = 1 #hardcoded, discovered trial and error
    while len(light_connections_map)>1:
        corners = []
        on_the_edge = set([])
        for l in light_connections_map.keys():
            if len(light_connections_map[l]) == 2:
                corners.append(l)
                on_the_edge.add(l)
            if len(light_connections_map[l]) == 3:
                on_the_edge.add(l)
        # grid_size = int(len(light_connections_map.keys())**(1/2))
        # print(len(on_the_edge), len(light_connections_map), grid_size)
        # let's sort the edge (starts end ends with the same corner
        if next_corners is not None:
            corners = next_corners
        else:
            corners = corners[2:] + corners[:2] # hardcoded, discovered trial and error
        next_corners = [list(filter(lambda cx: cx !=c and  cx in light_connections_map[list(light_connections_map[c])[1]] , light_connections_map[list(light_connections_map[c])[0]]))[0] for c in corners] 
        grid_edge = [corners[0]]
        can_walk_edge = True
        while can_walk_edge:
            can_walk_edge = False
            for lc in light_connections_map[grid_edge[-1]]:
                if lc in on_the_edge and lc not in grid_edge:
                    can_walk_edge = True
                    grid_edge.append(lc)
                    break 
        c1 = grid_edge.index(corners[1])
        c3 = grid_edge.index(corners[3])
        grid_edge_reversed = grid_edge[:1] + grid_edge[1:][::-1]
        if corner_order is None:
            if c1 > c3:
                corner_order = -1
            else:
                corner_order = 1
        else:
            if (c1 > c3 and corner_order == 1) or \
               (c1 < c3 and corner_order == -1):
                grid_edge, grid_edge_reversed = grid_edge_reversed, grid_edge

        # print("layer num: ", layer_num)
        # print('Corners: ', corners)
        # print('Next corners: ', next_corners)
        # print('Grid edge: ', grid_edge)
        # print('Grid edge reversed: ', grid_edge_reversed)
        # print('should reverse grid edge: ', grid_edge.index(list(corners)[1]), grid_edge.index(list(corners)[3]))


        # let's pick a corner: 
        i = layer_num
        layer_size = int(len(light_connections_map)**(1/2))
        for idx in range(layer_size):
            lightgrid[i][i+idx] = grid_edge[idx]
            lightgrid[grid_size-i-1][i+idx] = grid_edge_reversed[layer_size-1:layer_size*2-1][idx]
            lightgrid[i+idx][grid_size-i-1] = grid_edge[layer_size-1:layer_size*2-1][idx]
            lightgrid[i+idx][i] = (grid_edge_reversed)[idx]
        
        # [print("".join([str(lgi).rjust(5," ") for lgi in lg])) for lg in lightgrid]


        # if (1 in on_the_edge) or (2 in on_the_edge) or (3 in on_the_edge):
        #     print(layers, " -> ", on_the_edge)
        for l in on_the_edge:
            for lc in light_connections_map.keys():
                if l in light_connections_map[lc]:
                    light_connections_map[lc].remove(l)
            light_connections_map.pop(l, None)
        layer_num += 1

    [print("".join([str(lgi).rjust(5," ") for lgi in lg])) for lg in lightgrid]
    expected_coords = {}
    expected_coords[1] = (47,30)
    expected_coords[2] = (29,59)
    expected_coords[3] = (56,35)
    expected_coords[2026] = (0,0)
    for lg_l in range(grid_size):
        for lg_c in range(grid_size):
            if lightgrid[lg_l][lg_c] in [1,2,3,2026]:
                print(lightgrid[lg_l][lg_c], " -> ", (lg_l, lg_c), (expected_coords[lightgrid[lg_l][lg_c]][0] - lg_l, expected_coords[lightgrid[lg_l][lg_c]][1] - lg_c))


    print("Middle: ", list(light_connections_map.keys()))
    # print(corners)
    # print(on_the_edge)


if __name__ == "__main__":
    file_path = 'input.txt'  # Replace with your actual file path
    # file_path = 'input_test.txt'  # Replace with your actual file path
    input = read_input(file_path)
    connections = parse_input(input)
    # print(connections)

    find_middle(connections)

