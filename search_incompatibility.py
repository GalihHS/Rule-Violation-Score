

def get_incompatibility(input_file):
    compatibility_dict = {}
    with open(input_file, "r") as f:
        lines = f.readlines()
        for line in lines:
            parts = line.strip().split(" : ")
            if len(parts) == 1:
                compatibility_dict[parts[0][:-2]] = []
            else:
                compatibility_dict[parts[0]] = parts[1].split()
    return compatibility_dict
