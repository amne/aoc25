def read_map(file_path):
    with open(file_path, 'r') as file:
        map_data = [line.strip() for line in file.readlines()]
    return map_data

def find_next_tree_line(map_data, current_line):
    if current_line >= len(map_data):
        return None  # No more lines with trees
    while map_data[current_line].find('#') == -1:
        current_line += 1
        if current_line >= len(map_data):
            return None  # No more lines with trees
    return current_line


def count_squares_rotated(map_data):
    count = 0
    root_tree_line = find_next_tree_line(map_data, 0)
    while root_tree_line is not None:
        root_tree_column = map_data[root_tree_line].find('#',0)
        right_root_column = root_tree_column
        while root_tree_column >= 0:
            max_right_root_line = min(root_tree_column + root_tree_line, len(map_data)-1)
            right_root_line = root_tree_line
            while right_root_line <= max_right_root_line:
                right_root_column = map_data[right_root_line].find('#', max(root_tree_column, right_root_column) + 1)
                if right_root_column == -1:
                    right_root_line += 1
                    continue
                square_size = (right_root_column - root_tree_column + 1, right_root_line - root_tree_line + 1)
                next_tree_line = root_tree_line + square_size[0] - 1
                next_tree_column = root_tree_column - square_size[1] + 1
                right_next_tree_line = right_root_line + square_size[0] - 1
                right_next_tree_column = right_root_column - square_size[1] + 1
                if next_tree_line < len(map_data) and right_next_tree_line < len(map_data) and next_tree_column < len(map_data) and right_next_tree_column < len(map_data):
                    if (map_data[next_tree_line][next_tree_column] == '#' and
                        map_data[right_next_tree_line][right_next_tree_column] == '#'):
                        count += 1
            root_tree_column = map_data[root_tree_line].find('#',root_tree_column + 1)
        root_tree_line = find_next_tree_line(map_data, root_tree_line + 1)
    return count



if __name__ == "__main__":
    file_path = 'input.txt'  # Replace with your actual file path
    map_data = read_map(file_path)
    print("Map data:")
    for line in map_data:
        print(line)
    square_count = count_squares_rotated(map_data)
    print(f"Number of squares formed by trees: {square_count}")
