ALPHABET=set(["r","o","y","g","b","v"])

def read_barcodes(file_path):
    with open(file_path, 'r') as file:
        barcodes = [line.strip() for line in file.readlines()]
    return barcodes 

def match_barcodes(target, actual):
    for c in range(len(target)):
        if target[c] == '?' or target[c] == actual[c]:
            continue
        else:
            return False
    return True

def repeat_instructions(instructions, length):
    repeated = []
    while len(repeated) < length:
        repeated.extend(instructions)
    return "".join(repeated[:length])


def find_minimum_instructions(barcode):
    # start with a list of sets
    # - empty set where current barcode has ?
    # - (instruction) where barcode has one
    # then jump cursor_length chars ahead and now 
    # add letters from the barcode to each set
    # if any of the sets now has more than one char, 
    # stop and increase current length and start over
    current_length = 1
    current_pos = 0
    while current_length <= len(barcode):
        current_set = [set([]) for _ in range(current_length)]
        current_pos = 0
        can_use = True
        while can_use and current_pos < len(barcode):
            for i in range(current_length):
                if current_pos + i >= len(barcode):
                    c = '?'
                else:
                    c = barcode[current_pos+i]
                if c != '?':
                    current_set[i].add(c)
                    if len(current_set[i]) > 1:
                        can_use = False
                        break
            current_pos += current_length
        if can_use:
            minimum_instructions = ""
            for i in range(current_length):
                if len(current_set[i]) == 0:
                    minimum_instructions += "r"
                else:
                    minimum_instructions += list(current_set[i])[0]
            return minimum_instructions
        current_length += 1
    raise ValueError("Not possible")



if __name__ == "__main__":
    file_path = 'input.txt'  # Replace with your actual file path
    # file_path = 'input_test.txt'  # Replace with your actual file path
    barcodes = read_barcodes(file_path)
    print("Barcodes data:")
    sum_min_instructions = 0
    for line in barcodes:
        min_instructions = find_minimum_instructions(line)
        sum_min_instructions += len(min_instructions)
        # repeated_instructions = repeat_instructions(min_instructions, len(line))
        # matches = match_barcodes(line, repeated_instructions)
        # print(f"{line} -> {min_instructions} -- {len(min_instructions)} --- {repeated_instructions} [{matches}]")
    print(sum_min_instructions)


    # minimum_instructions = find_minimum_instructions(barcodes[2])
    # print(f"Minimum instructions: {minimum_instructions}")

