colors = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5
}

def read_program(file_path):
    with open(file_path, 'r') as file:
        program = file.readlines()[0].strip()
    return program

def calc_distance(color_from, color_to):
    distance = colors[color_to] - colors[color_from]
    if distance <= 0:
        distance += 6
    return distance

def optimize_program(program):
    # sort program such descending order by color index
    local_colors = {color: colors[color] for color in set(program)}
    local_colors['r'] = 6
    sorted_program = "".join(sorted(program, key=lambda color: local_colors[color], reverse=True))
    return sorted_program

def walk_program(program):
    total_distance = 0
    color_from = 'r'
    for color_to in program:
        distance = calc_distance(color_from, color_to)
        total_distance += distance
        color_from = color_to
    return total_distance

if __name__ == "__main__":
    file_path = 'input.txt'  # Replace with your actual file path
    program = read_program(file_path)
    optimized_program = optimize_program(program)
      # Replace with your actual program
    total_distance = walk_program(program)
    optimized_distance = walk_program(optimized_program)
    print("Original program:", program)
    print("Optimized program:", optimized_program)
    print("Original distance:", total_distance)
    print("Optimized distance:", optimized_distance)
