def read_buttons(file_path):
    with open(file_path, 'r') as file:
        buttons = [line.strip() for line in file.readlines()]
    return buttons[0].split() 

def determine_button_action(button):
    button = button.strip("][")
    if button.isnumeric(): 
        return ("append", str(button))
    if len(button.split("->")) > 1:
        tr = button.split("->")
        return ("transform", tr[0], tr[1])
    if button == "oct":
        return ("oct", None)
    if button == "bksp":
        return ("bksp", None)
    if button[0] == "*":
        return ("mul", button[1:])
    if button[0] == "/":
        return ("div", button[1:])
    raise ValueError("Oh oh")

def press_buton(input, button):
    # what type of button is it
    action = determine_button_action(button)
    match action[0]:
        case "append":
            if input == "0":
                return action[1]
            else:
                return input + action[1]
        case "transform":
            return input.replace(action[1], action[2])
        case "oct":
            if int(input) == 0:
                return "0"
            else:
                return oct(int(input)).lstrip("0o")
        case "bksp":
            if len(input) == 1: 
                return "0"
            else: 
                return input[:-1]
        case "mul":
            return str(int(input)*int(action[1]))
        case "div":
            return str(int(input)//int(action[1]))

def permute_buttons(take, all):
    current_permutation = [-1] * take
    k = 0
    permutations = []
    while k >= 0:
        current_permutation[k] += 1
        if current_permutation[k] == len(all):
            k -= 1
            continue
        if k < take - 1:
            k += 1
            current_permutation[k] = -1
            continue
        permutations.append([x for x in current_permutation])
        # print(current_permutation)

    permutations = [[all[pb] for pb in p] for p in permutations]

    # prune useless permutations(oct, bksp, * or / make no sense as first buttons)
    def is_useful(permutation):
        action = determine_button_action(permutation[0])
        if action[0] in ["oct","bksp","mul","div"]:
            return False
        if action[0] == "transform" and action[1] != "0":
            return False
        return True

    permutations = list(filter(is_useful, permutations))

    return permutations


def press_buttons(buttons):
    input = "0"
    for b in buttons:
        input = press_buton(input, b)

    return input



        



if __name__ == "__main__":
    file_path = 'input.txt'  # Replace with your actual file path
    buttons = read_buttons(file_path)
    print("Buttons data:")

    permutations = permute_buttons(3, buttons)
    cooktimes = set(["0"])
    for p in permutations:
        cooktime = press_buttons(p)
        cooktimes.add(cooktime)
        print(p, cooktime)
    print(cooktimes)
    print("Cook times: ", sum([int(c) for c in cooktimes]))
