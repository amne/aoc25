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
      # Replace with your actual program
    total_distance = walk_program(program)
    print("Total distance:", total_distance)

