# find contraptions, apparatuses and gizmos

def read_ids(file_path):
    with open(file_path, 'r') as file:
        ids = [line.strip() for line in file.readlines()]
    return ids

def get_top_3_ids(ids):
    id_counts = {}
    for id in ids:
        if id in id_counts:
            id_counts[id] += 1
        else:
            id_counts[id] = 1
    sorted_ids = sorted(id_counts.items(), key=lambda x: x[1], reverse=True)
    top_3_ids = [id for id, count in sorted_ids[:3]]
    bottom_3_ids = [id for id, count in sorted_ids[-3:]]
    return top_3_ids, bottom_3_ids

if __name__ == "__main__":
    file_path = 'input.txt'  # Replace with your actual file path
    ids = read_ids(file_path)
    top_3_ids, bottom_3_ids = get_top_3_ids(ids)
    print("Top 3 IDs:", top_3_ids)
    print("Multiplication of Top 3 IDs:", eval('*'.join(top_3_ids)))
    print("Bottom 3 IDs:", bottom_3_ids)
    print("Multiplication of Bottom 3 IDs:", eval('*'.join(bottom_3_ids)))
