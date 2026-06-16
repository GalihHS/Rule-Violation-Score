
def create_compatibility_dict(table_names,train_file,test_file):

    set_table_names = {x: [] for x in set(table_names)}

    all_lines = []
    with open(train_file, "r") as f:
        all_lines = f.readlines()
    with open(test_file, "r") as f:
        all_lines += f.readlines()

        for relation in table_names:
            links_for_relation = []
            for line in all_lines:
                parts = line.strip().split()
                if parts[1] == relation:
                    links_for_relation.append((parts[0], parts[2]))

            for line in all_lines:
                parts = line.strip().split()
                if parts[1] != relation:
                    if (parts[0], parts[2]) in links_for_relation:
                        if parts[1] not in set_table_names[relation]:
                            set_table_names[relation].append(parts[1])

    return set_table_names