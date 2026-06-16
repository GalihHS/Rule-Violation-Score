
from get_table_names import get_table_names
    

with open("fb15k-237_modified/compatibility_relations_old.txt", "w") as g:

    mln_rule_file = "fb15k-237_modified/MLN_rule.txt"
    train_file = "fb15k-237_modified/train.txt"
    test_file = "fb15k-237_modified/test.txt"
    table_names = get_table_names(mln_rule_file,train_file) #All the relations in fb15k-237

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

    

    for elem in set_table_names:
        g.write(elem + " : " + "\t".join(set_table_names[elem]) + "\n")
    