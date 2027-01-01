def read_input(file_path):
    with open(file_path, 'r') as file:
        input = [line.strip() for line in file.readlines()]
    return input 

def parse_input(input):
    seed = input[0].split(": ")[1]
    password_start = int(input[1].split(": ")[1])
    password_length = int(input[2].split(": ")[1])

    password_container = seed
    step = 1
    while len(password_container) < password_start + password_length:
        extension = password_container[step-1:step-1+step][::-1]
        password_container += extension
        step += 1
    return password_container[password_start-1:password_start+password_length-1]

if __name__ == "__main__":
    file_path = 'input.txt'  # Replace with your actual file path
    # file_path = 'input_test.txt'  # Replace with your actual file path
    input = read_input(file_path)
    print("word pass: " + parse_input(input))



