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

def press_buttons(buttons):
    input = "0"
    for b in buttons:
        input = press_buton(input, b)

    return input

def is_useful(permutation):
    action = determine_button_action(permutation[0])
    if action[0] in ["oct","bksp","mul","div"]:
        return False
    if action[0] == "transform" and action[1] != "0":
        return False
    return True


def permute_buttons(take, all):
    current_permutation = [-1]
    k = 0
    permutations = []
    cooktimes = set(["0"])
    while k >= 0:
        current_permutation[k] += 1
        if current_permutation[k] == len(all):
            k -= 1
            continue
        if not is_useful([all[pb] for pb in current_permutation[:k+1]]):
            continue
        if determine_button_action(all[current_permutation[k]])[0] == 'bksp' and \
            len(set([determine_button_action(all[pb])[0] for pb in current_permutation[:k]])) == 1 and \
            determine_button_action(all[current_permutation[0]])[0] == 'append':
            continue
        
        cooktime = press_buttons([all[pb] for pb in current_permutation[:k+1]])
        if len(cooktime) > 4 or cooktime in cooktimes:
            continue

        cooktimes.add(cooktime)
        
        # print(cooktime.rjust(6, " ") ," [", str(len(cooktimes)).rjust(10," ") ,"] -> ", [all[pb] for pb in current_permutation[:k+1]])
        k += 1
        if k == len(current_permutation):
            current_permutation.append(-1)
            continue
        else:
            current_permutation[k] = -1
        # permutations.append([x for x in current_permutation])
        # print(current_permutation)

    # permutations = [[all[pb] for pb in p] for p in permutations]
    #
    # # prune useless permutations(oct, bksp, * or / make no sense as first buttons)
    #
    # permutations = list(filter(is_useful, permutations))

    return cooktimes




        



if __name__ == "__main__":
    file_path = 'input.txt'  # Replace with your actual file path
    buttons = read_buttons(file_path)
    print("Buttons data:")

    cooktimes = permute_buttons(12, buttons)
    cooktimes = list(cooktimes)
    cooktimes.sort()
    # print(cooktimes)
    print("Cook times: ", sum([int(c) for c in cooktimes]))
