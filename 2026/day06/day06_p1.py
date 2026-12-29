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
    while len(light_connections_map)>1:
        corners = set([])
        on_the_edge = set([])
        for l in light_connections_map.keys():
            if len(light_connections_map[l]) == 2:
                corners.add(l)
                on_the_edge.add(l)
            if len(light_connections_map[l]) == 3:
                on_the_edge.add(l)

        for l in on_the_edge:
            for lc in light_connections_map.keys():
                if l in light_connections_map[lc]:
                    light_connections_map[lc].remove(l)
            light_connections_map.pop(l, None)

    print(list(light_connections_map.keys()))
    # print(corners)
    # print(on_the_edge)


if __name__ == "__main__":
    file_path = 'input.txt'  # Replace with your actual file path
    # file_path = 'input_test.txt'  # Replace with your actual file path
    input = read_input(file_path)
    connections = parse_input(input)
    # print(connections)

    find_middle(connections)

