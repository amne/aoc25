def read_input(file_path):
    with open(file_path, 'r') as file:
        input = [line.strip() for line in file.readlines()]
    return input 

def parse_input(input):
    seed = input[0].split(": ")[1]
    password_start = int(input[1].split(": ")[1]) + 100000000000000
    password_length = int(input[2].split(": ")[1])

    password_container = seed
    step = 1
    virtual_length = len(seed)
    while True:
        if virtual_length+step >= password_start:
            break
        virtual_length += step 
        step += 1
    reduced_step = 1
    two_step = 0
    if virtual_length + step < password_start + password_length:
        print("two step")
        two_step = 1
    while len(password_container) < (step + two_step) * 2:
        extension = password_container[reduced_step-1:reduced_step*2-1][::-1]
        password_container += extension
        reduced_step += 1

    virtual_password_container = password_container[step-1:step-1+step][::-1]
    if two_step:
        virtual_password_container += password_container[step:step+step+1][::-1]
    virtual_password = virtual_password_container[password_start-virtual_length-1:password_start+password_length-virtual_length-1]
    print(f"step: {step}")
    print(f"computed steps: {step}")
    print(f"indices: {step-1}:{step*2-1} -> {virtual_length}:{virtual_length+step}")
    print(f"virtual length: {virtual_length}")
    print(f"length: {len(password_container)}")
    print(f"virtual password: password_container[{password_start-virtual_length-1}:{password_start+password_length-virtual_length-1}] -> {virtual_password}")


    target = "edebcaac"
    print(f"target: {target}")
    # return password_container[password_start-1:password_start+password_length-1]

if __name__ == "__main__":
    file_path = 'input.txt'  # Replace with your actual file path
    # file_path = 'input_test.txt'  # Replace with your actual file path
    input = read_input(file_path)
    parse_input(input)


